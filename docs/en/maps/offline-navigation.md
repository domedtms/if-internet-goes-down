# Navigate with your phone offline

[Project home](../../../README.md) · [Italiano](../../it/maps/offline-navigation.md) · [Map data and GPX backups](offline-map-data.md)

Suppose you arrive by train, walk to your accommodation and need to get back by a different street. Before leaving home, make sure your phone can find the station by name and work out both walks with mobile data off. Choose **Organic Maps** for a straightforward place search and directions. Choose **OsmAnd** if you also want to back up the regional map and your settings for use in another installation.

[Organic Maps](#prepare-organic-maps) · [OsmAnd](#prepare-osmand) · [Departure check](#try-the-journey-offline) · [Recovery](#keep-a-working-copy)

## Choose the area

Download the app’s regional **vector map** while you have internet. The app draws streets from local data, searches the names it has indexed and calculates paths along connected roads or trails for your travel mode. Seeing two towns on a world overview tells you little about the streets between them. Include your starting point, the whole journey, a plausible detour and the way back. Check the sizes shown on your phone and leave room for updates.

![A journey from A to B crosses three map regions. Both endpoints lie outside the middle region, which also contains part of a possible detour.](../../../assets/diagrams/maps/route-coverage.svg)

*Illustrative journey. Download all three regions for the solid route and the dashed alternative.*

## Prepare Organic Maps

1. Install the app using the project’s links to the **App Store** for iPhone or **Google Play** or **F-Droid** for Android. Open it while connected. In **Download Maps**, find the region containing the station and start its download. Repeat for any adjoining regions along the journey. Wait for each to finish and zoom in until you can distinguish streets around the station. Menu labels and button positions can vary with the release and language. [Organic Maps downloads and features](https://organicmaps.app/) · [Map download help](https://organicmaps.app/faq/map/cant-download-maps/)
2. Tap **Search**, enter the station name and check the town on the result. Select the station and choose **Route From**. Find your accommodation by name or select its entrance on the map, then choose **Route To** and the walking icon. Inspect the first street and the side of the station where the walk begins. A different starting point lets you preview the walk at home. At the station, use your current position as the start and tap **Start** for guidance. [Organic Maps route controls](https://organicmaps.app/faq/map/how-to-create-a-route/)
3. Before a later trip, reconnect and check the downloaded regions for updates. If a download stalls, check free space and retry on a reliable network. Keep the existing map available until you have a connection for any replacement. [Organic Maps update help](https://organicmaps.app/faq/map/cant-download-maps/)

## Prepare OsmAnd

1. Install OsmAnd from **Google Play** on Android or the **App Store** on iPhone. The first map suggestion may be for home. For the destination, open **Menu → Maps & Resources**. On Android select **Downloads**. On iOS select the region from the map catalog. Search or browse to the region, choose **Standard map** and download it. In **Local**, confirm that each region on your route is present and active. Use **Updates** when you next have connectivity. Free editions limit regional downloads, and updates count toward the allowance. Check the terms for your platform before using the allowance on a trial region. [Map downloads](https://osmand.net/docs/user/start-with/download-maps/) · [Local maps and updates](https://osmand.net/docs/user/personal/maps-resources/) · [Android editions](https://osmand.net/docs/user/purchases/android/) · [iOS editions](https://osmand.net/docs/user/purchases/ios/)
2. Use the magnifying glass to look up the station or an address in the destination town. In **Menu → Navigation**, select the walking profile. Set the departure to the station and the destination to the entrance you found. Keep OsmAnd’s offline routing engine selected if you previously configured an online one. Let it calculate the walk and inspect the turns. On arrival, set the departure to your current position to start guidance. [Searching in OsmAnd](https://osmand.net/docs/user/search/search-all/) · [Preparing a route](https://osmand.net/docs/user/navigation/setup/route-navigation/)
3. Add terrain data only if it serves the trip. OsmAnd lists contour lines and terrain resources separately, with availability depending on region and edition. Organic Maps can display an elevation profile where altitude data exists. For a train or bus connection, save the operator’s timetable for the date of travel. A mapped stop or an estimated transit itinerary cannot confirm today’s departures, cancellations or last service. [OsmAnd map resources](https://osmand.net/docs/user/personal/maps-resources/) · [OsmAnd transit routing](https://osmand.net/docs/user/navigation/routing/public-transport-navigation/) · [Organic Maps features](https://organicmaps.app/)

## Try the journey offline

Close the app, switch off Wi-Fi and mobile data, and leave the phone’s **Location Services** on. Reopen the app and check three things independently.

| Check | What to look for |
| --- | --- |
| Find a place | Search for a nearby street or landmark you have never opened. Check the town and zoom in. If the street appears but its house number is missing, mark the entrance yourself while you can verify it. |
| Calculate a new walk | Choose fresh endpoints, including one across the region boundary if your trip crosses it. Change the destination to a side street and calculate again. If routing fails, check the middle regions, travel mode and offline routing settings. A visible street may lack a mapped connection or allow only certain users. |
| Locate the phone | Outdoors with a clear view of the sky, grant the app precise location while in use and tap the location control. Compare the marker and its accuracy circle with a known landmark. A phone with a GNSS receiver can get a satellite fix without internet. Network assistance can speed up the first fix, and phones can use Wi-Fi or cell networks to estimate position. Allow extra time offline. Buildings and tunnels can block reception even when the map opens perfectly. [Location troubleshooting](https://organicmaps.app/faq/map/can-not-find-position/) |

For a remote trip, carry an independent map you know how to use, such as a suitable paper topographic map and compass. Check access, weather and closures before departure. Follow signs and conditions on the ground, especially where a suggested path meets a locked gate or an unsafe crossing.

## Keep a working copy

**For a second phone**, install the app and download the same regions while still online. Transfer your saved places and tracks using the [GPX workflow](offline-map-data.md#move-a-trip-between-apps). Repeat the three offline checks on that phone. An exported track alone leaves the replacement phone without the regional map.

**For an OsmAnd restore**, you can also save a local `.osf` backup. On Android use **Menu → Settings → Import/export → Export to file**. On iOS use **Menu → Settings → Local backup → Back up as file**. Select the standard maps under resources, plus any tracks, favorites and profiles you need. Save the result outside the app and copy it to another device or drive. In a compatible, already installed OsmAnd, use **Import** in the same Android menu or **Restore from file** on iOS. Check the restored contents in **Local**, then search and calculate a route offline. [OsmAnd local backup and restore](https://osmand.net/docs/user/personal/import-export/)

A reset phone still needs the app itself. On iPhone, keep the app installed and check that automatic offloading is disabled before a trip. An offloaded app keeps its documents but needs to be downloaded again. For either platform, a prepared second device gives you a recovery option during an outage. [Apple’s storage guide](https://support.apple.com/en-us/108429)

*Official sources reviewed 1 December 2026. No app installation, regional download or field test was performed for this guide. The offline checks are for you to perform on your device.*
