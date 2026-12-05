package com.shihanzi.app;

import android.appwidget.AppWidgetManager;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.util.Base64;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.io.File;
import java.io.FileOutputStream;

/** The page's side of the home-screen widget (WordWidget.java). The page hands over today's word as a picture once it is
    uncovered, and hears "open" when the widget was tapped, also when that tap is what started the app. */
@CapacitorPlugin(name = "Widget")
public class WidgetPlugin extends Plugin {

    @Override
    public void load() { tapped(getActivity().getIntent()); }

    @Override
    protected void handleOnNewIntent(Intent intent) { tapped(intent); }

    private void tapped(Intent intent) {
        if (intent == null || !WordWidget.OPEN.equals(intent.getAction())) return;
        intent.setAction(Intent.ACTION_MAIN);   // once: the same tap must not open the word again when the page is rebuilt
        notifyListeners("open", new JSObject(), true);   // kept until the page listens
    }

    /** day: the day the word belongs to, as the page names it. png: its picture (base64), or empty for the gold foil */
    @PluginMethod
    public void set(PluginCall call) {
        Context ctx = getContext();
        String day = call.getString("day", ""), png = call.getString("png", "");
        File art = new File(ctx.getFilesDir(), WordWidget.ART), half = new File(ctx.getFilesDir(), WordWidget.ART + ".new");
        try {
            if (png.isEmpty()) art.delete();
            else {   // written beside it and then swapped in, so the widget never reads half a picture
                try (FileOutputStream out = new FileOutputStream(half)) { out.write(Base64.decode(png, Base64.DEFAULT)); }
                if (!half.renameTo(art)) throw new java.io.IOException("could not put the picture in place");
            }
        } catch (Exception e) {
            call.reject("the widget's picture was not saved", e);
            return;
        }
        ctx.getSharedPreferences(WordWidget.PREFS, Context.MODE_PRIVATE).edit().putString("day", png.isEmpty() ? "" : day).apply();
        JSObject r = new JSObject();
        r.put("widgets", WordWidget.refresh(ctx));
        call.resolve(r);
    }

    /** asks the home screen to add the widget (it shows its own "Add to home screen" question); false when it can't */
    @PluginMethod
    public void pin(PluginCall call) {
        AppWidgetManager m = AppWidgetManager.getInstance(getContext());
        JSObject r = new JSObject();
        r.put("asked", m.isRequestPinAppWidgetSupported() && m.requestPinAppWidget(new ComponentName(getContext(), WordWidget.class), null, null));
        call.resolve(r);
    }
}
