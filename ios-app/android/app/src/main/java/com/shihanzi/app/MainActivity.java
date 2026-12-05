package com.shihanzi.app;

import android.content.pm.ActivityInfo;
import android.os.Bundle;
import android.webkit.WebView;
import androidx.activity.EdgeToEdge;
import androidx.activity.OnBackPressedCallback;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        registerPlugin(SignInPlugin.class);
        registerPlugin(SystemPlugin.class);
        registerPlugin(SpeechPlugin.class);
        registerPlugin(WidgetPlugin.class);
        super.onCreate(savedInstanceState);
        EdgeToEdge.enable(this);
        // phones stay upright, tablets turn every way (res/values*/bools.xml)
        if (getResources().getBoolean(R.bool.upright_only)) setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_PORTRAIT);

        // the phone's Back: one page back inside ShiHanzi (the page closes its own pop-ups on that, as in a browser);
        // on the first page it leaves the app, which stays open in the background
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override
            public void handleOnBackPressed() {
                WebView web = bridge == null ? null : bridge.getWebView();
                if (web != null && web.canGoBack()) web.goBack();
                else moveTaskToBack(true);
            }
        });
    }
}
