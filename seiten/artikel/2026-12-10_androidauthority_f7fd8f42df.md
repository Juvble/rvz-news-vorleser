# Spotify could use Android's Live Updates to suggest devices

Quelle: https://www.androidauthority.com/spotify-live-updates-device-suggestions-3744901/
Datum laut Feed: 10.12. 06:54
Gelesen: 10.12. 09:31 (Berlin), 8587 Zeichen, vollständig, Links in Klammern

---

Affiliate links on Android Authority may earn us a commission. Learn more. (https://www.androidauthority.com/external-links/)

MOBILE (HTTPS://WWW.ANDROIDAUTHORITY.COM/MOBILE/)
Spotify could make moving music to another speaker easier with Android's Live Updates
Remember that cross-device feature Google teased at CES 2023?
Hillary KeverengeAssembleDebug
•

Dec 10, 2026 — 12:54 AM ET

•
Megan Ellis / Android Authority
Add Android Authority on Google:
Add to favorites
(https://andauth.co/AAGooglePreferredSource)
Google Discover
(https://andauth.co/AAGoogleDiscoverSource)
TL;DR
Spotify is working on support for Android 16’s Live Updates to proactively suggest playback devices.
These notifications would include a Connect button, allowing users to switch playback devices without opening Spotify.
The integration could bring to life the intelligent cross-device playback experience Google first announced at CES 2023.

As the tech world gears up for CES 2027 (https://www.androidauthority.com/best-of-ces-awards/), Spotify appears to be dusting off an idea Google pitched at CES nearly four years ago. At the 2023 edition (https://www.androidauthority.com/android-ces-2023-3262767/) of the trade show, Google revealed it was working with Spotify and YouTube Music on intelligent notifications that would proactively suggest nearby devices for music playback. Our latest APK teardown suggests Spotify may have found the perfect vehicle for bringing that idea to life: Android’s Live Updates (https://www.androidauthority.com/android-16-live-updates-demo-3528456/).

APK TEARDOWN

This reporting is based on work-in-progress code. These features may not ship.

Read more →

Spotify has been particularly busy behind the scenes this December. We’ve already uncovered plans for 14 custom app icons (https://www.androidauthority.com/spotify-custom-icons-3742817/), sharing imported content (https://www.androidauthority.com/save-to-spotify-sharing-3743079/), detailed playlist statistics (https://www.androidauthority.com/spotify-playlist-stats-feature-3744719/), and offline music video playback (https://www.androidauthority.com/spotify-music-video-downloads-3744723/). Now, digging through version 9.2.10 of Spotify’s Android app has revealed the following strings:

CODE
Copy Text
<string name="live_update_connect">Connect</string>
<string name="live_update_suggested_device">Suggested device</string>
<string name="notification_channel_device_suggestion_name">Device suggestions</string>

Currently, if you’re listening to music on your phone and want to move playback to a smart speaker or TV, you typically need to open Spotify’s device selection menu, find the right device, and connect to it. It’s fairly straightforward, but it still requires you to initiate the switch and pick the right device, which can be tedious if you have several connected speakers around your home.

Our top deals of the day
See all deals
(https://www.androidauthority.com/deals)
Carina C2 Battery Extender (https://clearbuy.com/redirect/35a3e424d48604ebc6b158ac6194d8d4d4b26163?pId=)
15% off
See price at PrismXR
(https://clearbuy.com/redirect/35a3e424d48604ebc6b158ac6194d8d4d4b26163?pId=)
Limited Time Deal!
CoolNest Ultra Memory Foam Mattress (https://clearbuy.com/redirect/87ab157e9fc341cb2607b07f0fc186fd36c51cd4?pId=)
20% off
See price at SweetNight
(https://clearbuy.com/redirect/87ab157e9fc341cb2607b07f0fc186fd36c51cd4?pId=)
Limited Time Deal!
Bubot 300P Cordless Pool Vacuum Robot (https://clearbuy.com/redirect/5f62cb2532a3c1e0d544fc4b1e837d8e547d5a62?pId=)
33% off
See price at Amazon
(https://clearbuy.com/redirect/5f62cb2532a3c1e0d544fc4b1e837d8e547d5a62?pId=)
Limited Time Deal!
Get A Free 30-Day Trial To Amazon Prime in time for Black Friday! (https://clearbuy.com/redirect/cc332a32aa4b153f803fadf940e61fe114780a6b?pId=)
See price at Amazon
(https://clearbuy.com/redirect/cc332a32aa4b153f803fadf940e61fe114780a6b?pId=)
Amazon Echo Time (https://clearbuy.com/redirect/a0b888511bcbcce29980b66c30a72b356af993ba?pId=)
50% off
See price at Amazon
(https://clearbuy.com/redirect/a0b888511bcbcce29980b66c30a72b356af993ba?pId=)

Spotify’s upcoming feature could essentially reverse that process. Rather than waiting for you to look for a playback device, Spotify would proactively suggest one through a Live Updates notification. The notification would display the device’s name alongside a Connect button, so you could transfer playback with a tap without opening the app or sifting through a list of available devices.

Spotify has added the android.permission.POST_PROMOTED_NOTIFICATIONS permission to its Android manifest, while the notification implementation explicitly uses the android.requestPromotedOngoing extra, indicating that the company intends to leverage Android’s Live Updates functionality.

Using the parameters we found in Spotify’s code, we recreated the notification to demonstrate how these suggestions could appear as a chip in the status bar, an expanded floating notification, and a card in the notification shade and on the lock screen. That prominent placement could make switching playback devices particularly convenient when you’re using another app or even when your phone is locked.

What I’m particularly curious about, though, is how intelligent these device suggestions will be.

I have several Google Home speakers scattered around my house, some in speaker groups. Ideally, I’d love for Spotify to suggest my kitchen speaker when I walk in to prepare breakfast, my bedroom speaker when I retire for the evening, or my TV when I settle down in the living room. And if I’m doing chores around the house, a suggestion to connect to my speaker group would be even better.

The real appeal here isn’t just saving a few taps. It’s the prospect of music following me around the house without having to constantly manage where it’s playing.

When Google outlined its plans in 2023 (https://blog.google/products-and-platforms/platforms/android/ces23-bettertogether-newexperiences/), it discussed using technologies such as Bluetooth Low Energy, Wi-Fi, and ultra-wideband (UWB) to recognize nearby devices, alongside contextual awareness to determine which device you might want to use. Spotify could take a similar approach, although we haven’t established whether its suggestions will be based on proximity, previous connections, listening habits, or a combination of these factors.

Robert Triggs / Android Authority

Of course, there’s a fine line between being helpful and pestering me every time I walk past a smart speaker. Spotify’s current implementation is configured to display these notifications for 30 seconds, with a default maximum of three presentations per hour. Both values are configurable, so Spotify could adjust them before the feature goes live.

The code also explicitly checks for Android SDK level 36, meaning the feature is being developed for devices running Android 16 or newer.

With CES 2027 just around the corner, it would be fitting to see Spotify deliver on an idea Google teased at the very same trade show four years ago. Whether we’ll see it in action anytime soon remains to be seen.

AUTHORITY INSIGHTS (HTTPS://WWW.ANDROIDAUTHORITY.COM/AUTHORITY-INSIGHTS/)
NEWS (HTTPS://WWW.ANDROIDAUTHORITY.COM/NEWS/)
Authority Insights (https://www.androidauthority.com/tag/authority-insights/)
Spotify (https://www.androidauthority.com/tag/spotify/)
Deals we’re watchingLIVE
See more deals → (https://www.androidauthority.com/deals/)
JBL Clip 4 (https://andauth.co/JBLClip4DealWidget) $39.95 
was
$79.95 at Amazon Record low!
BOTSLAB G980H 4K Front and Rear Dash Cam (https://andauth.co/BOTSLABG980HDealWidget) $89.79 
was
$137.79 at Amazon Record low!
Belkin 3-in-1 Qi2.2 Samsung Charging Station (https://andauth.co/BelkinQi2SamsungStationDealWidget) $42.99 
was
$64.99 at Amazon Record low!

Prices change often. Android Authority may earn a commission from these links.

+
Conversation

No one has commented yet. Start the conversation.

Write the first comment
Conversation
READERS' POLL

Which music streaming service offers the best year-end roundup?

It's now customary for music streaming services to offer their users a year-end listening stats roundup. But which platform does it best?

From:
Your Spotify Wrapped 2026 is now out with a host of new features and returning favorites
(https://www.androidauthority.com/spotify-wrapped-2026-release-features-availability-3742062/)
Spotify (Spotify Wrapped)
Apple Music (Apple Music Replay)
YouTube Music (YouTube Music Recap)
5 more options
Vote, then be the first to say why…