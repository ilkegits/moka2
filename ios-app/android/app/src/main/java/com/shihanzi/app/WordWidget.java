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

    /** wakes the widget at midnight, so yesterday's word turns back to gold. The half-hourly update
        (res/xml/word_widget.xml) is there as well, in case the phone skips it */
    private static void atMidnight(Context ctx, boolean on) { armMidnight(ctx, WordWidget.class, MIDNIGHT, on); }

    private static final long LEEWAY = 10 * 60 * 1000L;
    /** an alarm for the coming midnight (5 seconds past it) that wakes the phone, for this widget (to: its class, action:
        what it hears). A plain alarm (AlarmManager.set, until 2026-12-05) set in the afternoon came up to an hour late, and
        not while the phone slept. Exact where Android allows it without asking (before Android 12). From Android 12 an app
        may not ask for less than ten minutes' leeway without a permission the person has to give, and Android rings at the
        END of the leeway (seen on the emulator: 00:10:05 for 00:00:05 to 00:10:05), so the ten minutes are put before
        midnight and it rings at midnight. Armed once: drawing the widget again (the app opened at 23:55) must not move it
        to the late kind; the alarm's PendingIntent is kept until it rings or is taken back, so it says whether one is set */
    static void armMidnight(Context ctx, Class<?> to, String action, boolean on) {
        AlarmManager alarms = (AlarmManager) ctx.getSystemService(Context.ALARM_SERVICE);
        if (alarms == null) return;
        Intent i = new Intent(ctx, to).setAction(action);
        PendingIntent set = PendingIntent.getBroadcast(ctx, 0, i, PendingIntent.FLAG_NO_CREATE | PendingIntent.FLAG_IMMUTABLE);
        if (!on) { if (set != null) { alarms.cancel(set); set.cancel(); } return; }
        if (set != null) return;   // already set for the coming midnight
        PendingIntent tick = PendingIntent.getBroadcast(ctx, 0, i, PendingIntent.FLAG_IMMUTABLE);
        Calendar c = Calendar.getInstance();
        c.add(Calendar.DAY_OF_MONTH, 1); c.set(Calendar.HOUR_OF_DAY, 0); c.set(Calendar.MINUTE, 0); c.set(Calendar.SECOND, 5); c.set(Calendar.MILLISECOND, 0);
        long at = c.getTimeInMillis(), from = at - LEEWAY;
        if (from < System.currentTimeMillis() + 60 * 1000L) from = at;   // set in the last minutes before midnight: up to 10 minutes after it
        if (Build.VERSION.SDK_INT < Build.VERSION_CODES.S || alarms.canScheduleExactAlarms()) alarms.setExactAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, at, tick);
        else alarms.setWindow(AlarmManager.RTC_WAKEUP, from, LEEWAY, tick);
    }

    @Override
    public void onUpdate(Context ctx, AppWidgetManager m, int[] ids) { draw(ctx, m, ids); }

    @Override
    public void onReceive(Context ctx, Intent intent) {
        String a = intent.getAction();
        // midnight, or the clock or the time zone was changed: "today" may be another day now
        if (MIDNIGHT.equals(a)) Log.i("ShiWidget", "word: midnight, drawn again for " + today());   // android.sh waits for this line
        if (MIDNIGHT.equals(a) || Intent.ACTION_TIME_CHANGED.equals(a) || Intent.ACTION_TIMEZONE_CHANGED.equals(a)) {
            atMidnight(ctx, false);   // rung, or set for a midnight that has moved: drawing sets the next one
            refresh(ctx);
        }
        else super.onReceive(ctx, intent);
    }

    @Override
    public void onDisabled(Context ctx) { atMidnight(ctx, false); }   // the last widget was taken off the home screen
}
