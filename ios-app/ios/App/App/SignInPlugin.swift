import AuthenticationServices
import Capacitor
import CryptoKit

/// The app's own screen: Capacitor's, plus the sign-in plugin below and SystemPlugin.swift.
class AppViewController: CAPBridgeViewController {
    override func capacitorDidLoad() {
        bridge?.registerPluginInstance(SignInPlugin())
        bridge?.registerPluginInstance(SystemPlugin())
    }
}

/// The two sign-ins that have to be native. JavaScript side: ios-app/native.js.
/// - apple: the system's Sign in with Apple pop-up. Gives { token, nonce, name }.
/// - web: opens a sign-in page (Google refuses to run inside an app's own web view) and gives { url } it came back with.
/// - google: Google's own sign-in page, asked for by the app (Google Cloud project shicards, iOS client), so Google names
///   ShiHanzi and not Supabase's address. Gives { token, nonce }: Google's signed token for Supabase's signInWithIdToken.
///   PKCE: an iOS client has no secret, the verifier proves the code was asked for here.
/// Both reject with the code "CANCELLED" when the person closes them.
class SignInPlugin: CAPInstancePlugin, CAPBridgedPlugin {
    let identifier = "SignInPlugin"
    let jsName = "SignIn"
    let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "apple", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "web", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "google", returnType: CAPPluginReturnPromise)
    ]
    private var appleCall: CAPPluginCall?
    private var nonce = ""
    private var session: ASWebAuthenticationSession?

    @objc func apple(_ call: CAPPluginCall) {
        DispatchQueue.main.async {
            guard self.appleCall == nil else { call.reject("Already signing in"); return }
            // Apple signs the hash, Supabase is given the original: a stolen token can't be replayed
            self.nonce = SymmetricKey(size: .bits256).withUnsafeBytes { Data($0) }.map { String(format: "%02x", $0) }.joined()
            let request = ASAuthorizationAppleIDProvider().createRequest()
            request.requestedScopes = [.fullName, .email]
            request.nonce = SHA256.hash(data: Data(self.nonce.utf8)).map { String(format: "%02x", $0) }.joined()
            self.appleCall = call
            let controller = ASAuthorizationController(authorizationRequests: [request])
            controller.delegate = self
            controller.presentationContextProvider = self
            controller.performRequests()
        }
    }

    @objc func web(_ call: CAPPluginCall) {
        guard let text = call.getString("url"), let url = URL(string: text), url.scheme == "https",
              let scheme = call.getString("scheme") else { call.reject("Bad address"); return }
        DispatchQueue.main.async {
            let session = ASWebAuthenticationSession(url: url, callbackURLScheme: scheme) { back, error in
                self.session = nil
                if let back = back { call.resolve(["url": back.absoluteString]); return }
                let closed = (error as? ASWebAuthenticationSessionError)?.code == .canceledLogin
                call.reject(error?.localizedDescription ?? "Sign-in failed", closed ? "CANCELLED" : nil)
            }
            session.presentationContextProvider = self
            self.session = session
            if !session.start() { self.session = nil; call.reject("Couldn't open the sign-in page") }
        }
    }
}

extension SignInPlugin {
    private static func random() -> String {
        SymmetricKey(size: .bits256).withUnsafeBytes { Data($0) }.base64EncodedString()
            .replacingOccurrences(of: "+", with: "-").replacingOccurrences(of: "/", with: "_").replacingOccurrences(of: "=", with: "")
    }
    private static func hex(_ text: String) -> String { SHA256.hash(data: Data(text.utf8)).map { String(format: "%02x", $0) }.joined() }

    @objc func google(_ call: CAPPluginCall) {
        guard let client = call.getString("clientId"), client.hasSuffix(".apps.googleusercontent.com") else { call.reject("No client"); return }
        let scheme = "com.googleusercontent.apps." + client.replacingOccurrences(of: ".apps.googleusercontent.com", with: "")
        let redirect = scheme + ":/oauth2redirect"
        let verifier = Self.random(), state = Self.random(), nonce = Self.random()
        let challenge = Data(SHA256.hash(data: Data(verifier.utf8))).base64EncodedString()
            .replacingOccurrences(of: "+", with: "-").replacingOccurrences(of: "/", with: "_").replacingOccurrences(of: "=", with: "")
        var ask = URLComponents(string: "https://accounts.google.com/o/oauth2/v2/auth")!
        ask.queryItems = [
            URLQueryItem(name: "client_id", value: client), URLQueryItem(name: "redirect_uri", value: redirect),
            URLQueryItem(name: "response_type", value: "code"), URLQueryItem(name: "scope", value: "openid email profile"),
            URLQueryItem(name: "code_challenge", value: challenge), URLQueryItem(name: "code_challenge_method", value: "S256"),
            URLQueryItem(name: "state", value: state), URLQueryItem(name: "nonce", value: Self.hex(nonce)),
            URLQueryItem(name: "prompt", value: "select_account")
        ]
        DispatchQueue.main.async {
            let session = ASWebAuthenticationSession(url: ask.url!, callbackURLScheme: scheme) { back, error in
                self.session = nil
                guard let back = back else {
                    let closed = (error as? ASWebAuthenticationSessionError)?.code == .canceledLogin
                    call.reject(error?.localizedDescription ?? "Sign-in failed", closed ? "CANCELLED" : nil); return
                }
                let items = URLComponents(url: back, resolvingAgainstBaseURL: false)?.queryItems ?? []
                let value = { (name: String) in items.first { $0.name == name }?.value }
                if value("error") == "access_denied" { call.reject("Closed", "CANCELLED"); return }
                guard value("state") == state, let code = value("code") else { call.reject("No code came back"); return }
                // the code for Google's token, sent from here: an app page can't read Google's answer to it
                var form = URLComponents()
                form.queryItems = [
                    URLQueryItem(name: "code", value: code), URLQueryItem(name: "client_id", value: client),
                    URLQueryItem(name: "redirect_uri", value: redirect), URLQueryItem(name: "grant_type", value: "authorization_code"),
                    URLQueryItem(name: "code_verifier", value: verifier)
                ]
                var req = URLRequest(url: URL(string: "https://oauth2.googleapis.com/token")!)
                req.httpMethod = "POST"
                req.setValue("application/x-www-form-urlencoded", forHTTPHeaderField: "Content-Type")
                req.httpBody = form.percentEncodedQuery?.replacingOccurrences(of: "+", with: "%2B").data(using: .utf8)
                URLSession.shared.dataTask(with: req) { data, _, error in
                    guard let data = data, let json = try? JSONSerialization.jsonObject(with: data) as? [String: Any],
                          let token = json["id_token"] as? String else {
                        call.reject(error?.localizedDescription ?? "Google sent no sign-in token"); return
                    }
                    call.resolve(["token": token, "nonce": nonce])
                }.resume()
            }
            session.presentationContextProvider = self
            self.session = session
            if !session.start() { self.session = nil; call.reject("Couldn't open the sign-in page") }
        }
    }
}

extension SignInPlugin: ASAuthorizationControllerDelegate {
    func authorizationController(controller: ASAuthorizationController, didCompleteWithAuthorization authorization: ASAuthorization) {
        defer { appleCall = nil }
        guard let credential = authorization.credential as? ASAuthorizationAppleIDCredential,
              let data = credential.identityToken, let token = String(data: data, encoding: .utf8) else {
            appleCall?.reject("Apple sent no sign-in token"); return
        }
        // Apple gives the name only the very first time
        let name = credential.fullName.map { PersonNameComponentsFormatter().string(from: $0) } ?? ""
        appleCall?.resolve(["token": token, "nonce": nonce, "name": name])
    }

    func authorizationController(controller: ASAuthorizationController, didCompleteWithError error: Error) {
        let closed = (error as? ASAuthorizationError)?.code == .canceled
        appleCall?.reject(error.localizedDescription, closed ? "CANCELLED" : nil)
        appleCall = nil
    }
}

extension SignInPlugin: ASAuthorizationControllerPresentationContextProviding, ASWebAuthenticationPresentationContextProviding {
    private var window: ASPresentationAnchor { bridge?.viewController?.view.window ?? ASPresentationAnchor() }
    func presentationAnchor(for controller: ASAuthorizationController) -> ASPresentationAnchor { window }
    func presentationAnchor(for session: ASWebAuthenticationSession) -> ASPresentationAnchor { window }
}
