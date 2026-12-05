# Spotify is working on 14 new custom app icons

Quelle: https://www.androidauthority.com/spotify-custom-icons-3742817/
Datum laut Feed: 03.12. 23:07
Gelesen: 05.12. 14:21 (Berlin), 6275 Zeichen, vollständig, Links in Klammern

---

Affiliate links on Android Authority may earn us a commission. Learn more. (https://www.androidauthority.com/external-links/)

MOBILE (HTTPS://WWW.ANDROIDAUTHORITY.COM/MOBILE/)
Spotify is working on 14 custom app icons, and some could change with the sun
Unfortunately, these might be restricted to Premium subscribers.
Stephen SchenckAssembleDebug
•

Dec 3, 2026 — 5:07 PM ET

•
Add Android Authority on Google:
Add to favorites
(https://andauth.co/AAGooglePreferredSource)
Google Discover
(https://andauth.co/AAGoogleDiscoverSource)
TL;DR
Spotify appears to be working on a set of fourteen alternate app icons.
Eight of those icons are static, while six of them could from a “Daylist” icon that changes across the day.
It looks possible that Spotify may restrict access to Premium subscribers.

Custom icons (https://www.androidauthority.com/pixel-custom-icon-expansion-3733125/) can be a fun way to spruce up an old app, and while Spotify has had a rough go of things this past year with its poorly received disco icon (https://www.androidauthority.com/spotify-disco-ball-icon-gone-3677022/), the app doesn’t seem to have given up on the idea entirely, as we spot a whole new custom icon system in the works.

APK TEARDOWN

This reporting is based on work-in-progress code. These features may not ship.

Read more →

Even if that disco ball wasn’t a winner, custom icons are back in the spotlight as apps like YouTube try out new icon options (https://www.androidauthority.com/youtube-new-app-icons-2-3739722/) for Premium users. And now in version 9.2.8.2353 of Spotify for Android, we’ve spotted not one, not two, but fourteen alternate icon designs:

AssembleDebug / Android Authority

Eight of those icons are static:

B&W
Lilac
Orange
Puddle
Shock
Sunrise
Swamp green
Vintage

But then we also have all these “Daylist” icons. So, what’s going on with those?

Our top deals of the day
See all deals
(https://www.androidauthority.com/deals)
Rision Magic Pro Thermal Camera (https://clearbuy.com/redirect/c02bde528444422b5e896d50d3b0425636aa1873?pId=)
33% off
See price at Rision
(https://clearbuy.com/redirect/c02bde528444422b5e896d50d3b0425636aa1873?pId=)
Limited Time Deal!
RayNeo GT Max AR Glasses (https://clearbuy.com/redirect/41fb1d4f7d14784861987323516910e0a55d3e92?pId=)
21% off
See price at RayNeo
(https://clearbuy.com/redirect/41fb1d4f7d14784861987323516910e0a55d3e92?pId=)
Limited Time Deal!
Carina C2 Battery Extender (https://clearbuy.com/redirect/35a3e424d48604ebc6b158ac6194d8d4d4b26163?pId=)
15% off
See price at PrismXR
(https://clearbuy.com/redirect/35a3e424d48604ebc6b158ac6194d8d4d4b26163?pId=)
Limited Time Deal!
Mammotion LUBA mini 2 AWD (https://clearbuy.com/redirect/7264286441751165346ae3bcd060ccfd81ab8a05?pId=)
20% off
See price at Amazon
(https://clearbuy.com/redirect/7264286441751165346ae3bcd060ccfd81ab8a05?pId=)
Limited Time Deal!
CoolNest Ultra Memory Foam Mattress (https://clearbuy.com/redirect/87ab157e9fc341cb2607b07f0fc186fd36c51cd4?pId=)
20% off
See price at SweetNight
(https://clearbuy.com/redirect/87ab157e9fc341cb2607b07f0fc186fd36c51cd4?pId=)
Limited Time Deal!

Spotify added its Daylist dynamic playlist (https://www.androidauthority.com/spotify-playlist-shuffles-throughout-day-3478180/) a few years ago, offering fresh music that changes throughout your day. And just as those songs change, this icon could automatically update to change the app’s look. We see an explicit "Shifts with the time of day, just like your daylist" text string that directly telegraphs this behavior.

Looking further around, we find some additional text strings that appear related to the new icons:

CODE
Copy Text
<string name="appiconselectionelement_dynamic_indicator">Dynamic</string>
<string name="appiconselectionelement_action_view">View</string>
<string name="appiconselectionelement_app_restart_footnote">Your Spotify app will close to change your app icon. You’ll need to open the app again to continue listening.</string>
<string name="appiconselectionelement_button_set_icon">Set icon</string>
<string name="appiconselectionelement_icon_already_set">Already set</string>
<string name="appiconselectionelement_icon_unavailable">Not available</string>
<string name="appiconselectionelement_icon_unavailable_on_plan">Not available on your plan</string>

The one about needing to restart the app makes enough sense for the static icons, but we’re unsure what it might mean for Daylist — whether that will require an app restart to see the changing sky shades or not.

Those last couple strings could also be read as implying that users might need a Spotify Premium plan in order to take advantage of the custom icons — just like with YouTube. At least, while they don’t directly say as much, if they’re not available across all plans, we’d sure assume it’s the free listeners getting left out.

Admittedly, compared to the disco ball, these are a little… plain. Really, they’re just alternate color schemes, without much in the way of new design. But maybe that’s what Spotify’s users actually want. We’ll be curious to see how these are ultimately received, should Spotify ever choose to roll them out.

AUTHORITY INSIGHTS (HTTPS://WWW.ANDROIDAUTHORITY.COM/AUTHORITY-INSIGHTS/)
NEWS (HTTPS://WWW.ANDROIDAUTHORITY.COM/NEWS/)
Authority Insights (https://www.androidauthority.com/tag/authority-insights/)
Spotify (https://www.androidauthority.com/tag/spotify/)
Deals we’re watchingLIVE
See more deals → (https://www.androidauthority.com/deals/)
Fitbit Versa 4 (https://andauth.co/FitbitVersa4DealWidget) $119.95 
was
$199.95 at Amazon Save $80
🔥
Garmin Instinct 3 AMOLED Smartwatch (https://andauth.co/Instinct3DealWidget) $249.99 
was
$449.99 at Amazon Record low!
CMF Buds Pro 2 (https://andauth.co/CMFBudsPro2BlueDealWidget) $41.95 
was
$59 at Amazon 29% off

Prices change often. Android Authority may earn a commission from these links.

+
Conversation

No one has commented yet. Start the conversation.

Write the first comment
Conversation
READERS' POLL

Which Google app could use the biggest overhaul?

Google's apps are always changing behind the scenes. Which one do you think needs the biggest rework?

Google Messages
Gemini
Google Home
5 more options
16 votes · results after you vote
Vote, then be the first to say why…