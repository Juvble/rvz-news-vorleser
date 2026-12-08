# Here's an early look at how YouTube works on Android Auto

Quelle: https://www.androidauthority.com/youtube-android-auto-hands-on-early-look-3743772/
Datum laut Feed: 08.12. 05:11
Gelesen: 08.12. 08:44 (Berlin), 9110 Zeichen, vollständig, Links in Klammern

---

Affiliate links on Android Authority may earn us a commission. Learn more. (https://www.androidauthority.com/external-links/)

MOBILE (HTTPS://WWW.ANDROIDAUTHORITY.COM/MOBILE/)
Here's an early look at the YouTube app on Android Auto: Full app, 2160p playback, and PiP
YouTube on Android Auto is looking like a surprisingly big deal, but don't get too excited just yet.
Adamya SharmaAssembleDebug
•

Dec 7, 2026 — 11:11 PM ET

•
Adamya Sharma / Android Authority
Add Android Authority on Google:
Add to favorites
(https://andauth.co/AAGooglePreferredSource)
Google Discover
(https://andauth.co/AAGoogleDiscoverSource)
TL;DR
We manually enabled the official YouTube app on Android Auto to see how it works before it reaches more users.
It’s essentially the full YouTube app in landscape, with Shorts, Mixes, settings, picture-in-picture, and quality options up to 2160p.
The app streamed a 4K video file in our test, but the player window was smaller than 1080p, so you don’t actually see 4K.
We tested this on a phone, not in a car, and Google could change how it behaves before the wider rollout.

The official YouTube app started showing up on a beta version of Android Auto (https://www.androidauthority.com/android-auto-youtube-app-3743098/) last week, but only for a handful of users so far. Plenty of people, including many members of our team looking out for the feature on the Android Auto 18.3 beta still don’t have it. However, after a bit of tinkering, we managed to manually enable the feature and get a firsthand look at how YouTube works on Android Auto.

There’s one caveat before we get into it, though. We enabled the native YouTube app on Android Auto manually, and we tested it on a phone, not in an actual car. That’s why, the experience we’re presenting here may not be exactly what you’ll get when Google turns on YouTube support for your vehicle. Still, our findings should give you a good idea of what to expect.

APK TEARDOWN

This reporting is based on work-in-progress code. These features may not ship.

Read more →
How YouTube works on Android Auto

YouTube showed up for us in the Android Auto app launcher next to YouTube Music, Spotify, Maps, and the rest of the car apps. Android Auto also shows a “YouTube available” notification that reads “Open while parked,” with a button to launch the app. That’s in line with Google’s promise that video only plays while the car isn’t moving.

AssembleDebug / Android Authority

Opening the app is where things got interesting. In our testing, the YouTube app on Android Auto isn’t showing up as a stripped-down, car-specific version of YouTube. It looks and feels like the full YouTube app running in landscape mode inside Android Auto. You get the regular Home feed with filter chips, Shorts, Subscriptions with a channel list on the side, and the You tab. The video player has the usual buttons for liking, commenting, saving, and sharing, plus the Ask button and a “More videos” shortcut.

Mixes and playlists work too. They open in a side panel next to the player, although the queue thumbnails showed up as placeholder icons in our testing. Shorts play as well, pillarboxed in the middle of the wide car screen. Even the full Settings menu is there, with options like Restricted Mode and Stats for nerds.

Our top deals of the day
See all deals
(https://www.androidauthority.com/deals)
Timekettle W4 Pro (https://clearbuy.com/redirect/292671e16a3e4985a021ea8b466ef06a1a3b8138?pId=)
20% off
See price at Amazon
(https://clearbuy.com/redirect/292671e16a3e4985a021ea8b466ef06a1a3b8138?pId=)
Limited Time Deal!
AWOL VISION Aetherion Max (https://clearbuy.com/redirect/a4fb4b00cda7708bb4c5541445d1b059ee0adabd?pId=)
33% off
See price at AWOL
(https://clearbuy.com/redirect/a4fb4b00cda7708bb4c5541445d1b059ee0adabd?pId=)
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
CoolNest Ultra Memory Foam Mattress (https://clearbuy.com/redirect/87ab157e9fc341cb2607b07f0fc186fd36c51cd4?pId=)
20% off
See price at SweetNight
(https://clearbuy.com/redirect/87ab157e9fc341cb2607b07f0fc186fd36c51cd4?pId=)
Limited Time Deal!
Quality goes up to 2160p, but the player window doesn’t
AssembleDebug / Android Authority

At I/O in May, Google said YouTube on Android Auto would play video in 60fps full HD (https://www.androidauthority.com/android-auto-google-io-2026-features-material-3-widgets-video-apps-3665474/). In our testing, the player’s quality menu went well beyond that, listing every option from 144p up to 2160p. While video playback defaulted to Auto (720p), picking 2160 also worked.

We played one of our own Android Authority videos at 2160p, and with the side panel open, Stats for nerds put the player’s viewport at 1,458 x 820, below 1080p. Even full screen, the Android Auto display in our test was only 1,080 pixels tall, so the 4K video is scaled down either way.

Keep in mind that this was all tested on a phone. Android Auto sends the app to your car’s screen as a video stream, and the head unit sets that stream’s resolution. So what reaches an actual car display could be lower still. Google may also limit the options once the feature officially rolls out.

Picture-in-picture, media controls, and navigation

Elsewhere, our testing showed that picture-in-picture works inside the YouTube app on Android Auto. When you leave YouTube, playback carries on and Android Auto switches to its regular media controls.

In our testing, YouTube appeared as a media card next to Google Maps with the video’s thumbnail, a play/pause button, and 10-second skip buttons. It also got its own shortcut in the Android Auto taskbar.

AssembleDebug / Android Authority

Oddly, we could still open the YouTube app while a navigation route was active. Since we weren’t in an actual moving car, we don’t know if that’s intended or simply a side effect of testing on a phone. For the same reason, we couldn’t test the switch from parked to driving, where Google says video should turn into audio-only playback.

Background audio and YouTube Premium

In our earlier coverage, we said Google had promised audio playback while driving for YouTube Premium subscribers. Google’s announcement (https://blog.google/products-and-platforms/platforms/android/android-in-cars-updates/) doesn’t actually mention Premium. It only says that when you go from parked to drive, videos “safely and seamlessly transition to audio-only in apps that support background audio.”

READERS' POLL
How do you feel about YouTube video only playing when your car is parked?
It's the right call
54%
It should be optional for passengers
25%
It's too restrictive
13%
I don't mind either way
7%

Background play on YouTube is a Premium perk on phones, so it’s reasonable to expect the same here, but Google hasn’t confirmed it. The account we tested with had Premium, so we couldn’t check how the app behaves without it. The first users who got the app on Android Auto also reported (https://www.androidauthority.com/android-auto-youtube-app-3743098/) that background audio while driving isn’t working for them yet.

Cars with Google built-in are getting a similar park-to-drive switch (https://www.androidauthority.com/google-built-in-cars-play-store-youtube-upgrade-3722706/) for YouTube, and modded clients like Morphe (https://www.androidauthority.com/youtube-video-android-auto-morphe-3740722/) already put YouTube videos on Android Auto screens while parked. The official app looks like the more complete option, mostly because it’s the full app. Just remember that what we tested was enabled manually, and Google could change the experience before it reaches everyone.

NEWS (HTTPS://WWW.ANDROIDAUTHORITY.COM/NEWS/)
Android Auto (https://www.androidauthority.com/tag/android-auto/)
Authority Insights (https://www.androidauthority.com/tag/authority-insights/)
YouTube (https://www.androidauthority.com/tag/youtube/)
Deals we’re watchingLIVE
See more deals → (https://www.androidauthority.com/deals/)
🔥
Samsung Galaxy Tab S10 FE (https://andauth.co/GalaxyTabS10FEDealWidget) $349.99 
was
$549.99 at Amazon Save $200
TOZO HT3 (https://andauth.co/TOZOHT3DealWidget) $33.96 
was
$49.99 at Amazon Record low!
🔥
Samsung Galaxy Tab A11 Plus (256GB) (https://andauth.co/GalaxyTabA11PlusDealWidget) $279.99 
was
$379.99 at Amazon Save $100

Prices change often. Android Authority may earn a commission from these links.

+
Conversation

No one has commented yet. Start the conversation.

Write the first comment
Conversation
READERS' POLL

How do you feel about YouTube video only playing when your car is parked?

It's the right call
It should be optional for passengers
It's too restrictive
I don't mind either way
Vote, then be the first to say why…