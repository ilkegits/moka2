package com.shihanzi.app;

import android.app.AlarmManager;
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.graphics.Bitmap;
import android.graphics.BitmapFactory;
import android.os.Build;
import android.util.Log;
import android.widget.RemoteViews;
import java.io.File;
import java.util.Calendar;

/** The square home-screen widget, Word of the day. It shows one picture: gold foil ("Tap to scratch", kept inside the app as
    res/drawable-nodpi/widget_before.png) until today's word is uncovered in the app, then that word as a flashcard, which the
    app drew with its own fonts and handed over (WidgetPlugin.set, ../widget-art.js). The word's picture counts for its own
    day only: after midnight the gold is back, whether or not the app was opened. A tap opens the app on today's word. */
public class WordWidget extends AppWidgetProvider {

    static final String PREFS = "widget", ART = "widget-word.png";
    static final String OPEN = "com.shihanzi.app.WORD";          // the tap, sent to MainActivity (WidgetPlugin tells the page)
    private static final String MIDNIGHT = "com.shihanzi.app.WIDGET_MIDNIGHT";

    /** the day as the page names it (index.html, dayKey): year-month-day, months counted from 0 */
    static String today() {
        Calendar c = Calendar.getInstance();
        return c.get(Calendar.YEAR) + "-" + c.get(Calendar.MONTH) + "-" + c.get(Calendar.DAY_OF_MONTH);
    }

    /** draws every widget on the home screen again; returns how many there are */
    static int refresh(Context ctx) {
        AppWidgetManager m = AppWidgetManager.getInstance(ctx);
        int[] ids = m.getAppWidgetIds(new ComponentName(ctx, WordWidget.class));
        if (ids.length > 0) draw(ctx, m, ids);
        return ids.length;
    }

    private static void draw(Context ctx, AppWidgetManager m, int[] ids) {
        Bitmap word = null;
        if (today().equals(ctx.getSharedPreferences(PREFS, Context.MODE_PRIVATE).getString("day", "")))
            word = BitmapFactory.decodeFile(new File(ctx.getFilesDir(), ART).getPath());
        RemoteViews v = new RemoteViews(ctx.getPackageName(), R.layout.widget_word);
        if (word != null) v.setImageViewBitmap(R.id.widget_art, word);
        else v.setImageViewResource(R.id.widget_art, R.drawable.widget_before);
        Intent open = new Intent(ctx, MainActivity.class).setAction(OPEN).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
        v.setOnClickPendingIntent(R.id.widget_art, PendingIntent.getActivity(ctx, 0, open, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE));
        m.updateAppWidget(ids, v);
        atMidnight(ctx, true);
    }

    /** wakes the widget just after midnight, so yesterday's word turns back to gold. Not to the second: the phone may
        run it a little late, and the half-hourly update (res/xml/word_widget.xml) is there if it is skipped */
    private static void atMidnight(Context ctx, boolean on) {
        AlarmManager alarms = (AlarmManager) ctx.getSystemService(Context.ALARM_SERVICE);
        PendingIntent tick = PendingIntent.getBroadcast(ctx, 0, new Intent(ctx, WordWidget.class).setAction(MIDNIGHT), PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        if (alarms == null) return;
        if (!on) { alarms.cancel(tick); return; }
        Calendar c = Calendar.getInstance();
        c.add(Calendar.DAY_OF_MONTH, 1); c.set(Calendar.HOUR_OF_DAY, 0); c.set(Calendar.MINUTE, 0); c.set(Calendar.SECOND, 5); c.set(Calendar.MILLISECOND, 0);
        wakeAt(alarms, c.getTimeInMillis(), tick);
    }

    /** an alarm at "at" that the phone keeps, asleep or not. A plain alarm (AlarmManager.set, until 2026-12-05) set in the
        afternoon for midnight may come up to an hour late, so yesterday's word could stay until 1 am. Exact where the phone
        allows it without asking (before Android 12); from Android 12 an app may not ask for less than ten minutes' leeway
        without a permission the person has to give, so the new day shows by 00:10 at the latest. Waking the phone for it
        costs nothing: once a night, a few milliseconds */
    static void wakeAt(AlarmManager alarms, long at, PendingIntent tick) {
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S || alarms.canScheduleExactAlarms()) alarms.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, tick);
        else alarms.setWindow(AlarmManager.RTC_WAKEUP, at, 10 * 60 * 1000L, tick);
    }

    @Override
    public void onUpdate(Context ctx, AppWidgetManager m, int[] ids) { draw(ctx, m, ids); }

    @Override
    public void onReceive(Context ctx, Intent intent) {
        String a = intent.getAction();
        // midnight, or the clock or the time zone was changed: "today" may be another day now
        if (MIDNIGHT.equals(a)) Log.i("ShiWidget", "word: midnight, drawn again for " + today());   // android.sh waits for this line
        if (MIDNIGHT.equals(a) || Intent.ACTION_TIME_CHANGED.equals(a) || Intent.ACTION_TIMEZONE_CHANGED.equals(a)) refresh(ctx);
        else super.onReceive(ctx, intent);
    }

    @Override
    public void onDisabled(Context ctx) { atMidnight(ctx, false); }   // the last widget was taken off the home screen
}
