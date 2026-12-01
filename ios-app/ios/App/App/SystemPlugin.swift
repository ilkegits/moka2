import Capacitor
import SafariServices
import StoreKit

/// Two things only the system can do. JavaScript side: ios-app/native.js.
/// - safari: shows a web page in Safari's own page over the app, with Done to come back.
/// - restore: asks the App Store for what this Apple Account bought. Gives { ids }; rejects with "CANCELLED" when the
///   person closes Apple's sign-in.
class SystemPlugin: CAPInstancePlugin, CAPBridgedPlugin {
    let identifier = "SystemPlugin"
    let jsName = "System"
    let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "safari", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "restore", returnType: CAPPluginReturnPromise)
    ]

    @objc func safari(_ call: CAPPluginCall) {
        // SFSafariViewController crashes the app on any other kind of address
        guard let text = call.getString("url"), let url = URL(string: text),
              ["http", "https"].contains(url.scheme?.lowercased() ?? "") else { call.reject("Bad address"); return }
        DispatchQueue.main.async {
            guard var top = self.bridge?.viewController else { call.reject("No screen"); return }
            while let next = top.presentedViewController, !next.isBeingDismissed { top = next }
            if top is SFSafariViewController { call.resolve(); return }   // a double tap
            let page = SFSafariViewController(url: url)
            // the whole screen: no strip of the app left above it to tap by accident, only Done leads back
            page.modalPresentationStyle = .overFullScreen
            top.present(page, animated: true) { call.resolve() }
        }
    }

    @objc func restore(_ call: CAPPluginCall) {
        Task {
            do {
                try await AppStore.sync()
                var ids: [String] = []
                for await result in StoreKit.Transaction.currentEntitlements {
                    if case .verified(let bought) = result { ids.append(bought.productID) }
                }
                call.resolve(["ids": ids])
            } catch StoreKitError.userCancelled {
                call.reject("Cancelled", "CANCELLED")
            } catch {
                call.reject(error.localizedDescription)
            }
        }
    }
}
