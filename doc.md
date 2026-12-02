# Documentation and Quality Assurance

This document shows Group 21’s contributions by branch and the manual tests performed on the ESP32.

| Branch | Contributor | Contribution |
| --- | --- | --- |
| main | Shared branch | The integration branch containing the skeleton code and the merged application changes. |
| feature/2-2-startup-screen | leonbonstrom-prog | Updated the start-up |
| US1.1-Start-up-screen | Alano619 | Added the project name, app version, group number, and team members to the Start screen. |
| US2.1–Tile_Navigation | [alindkhudeeda-glitch](https://github.com/alindkhudeeda-glitch) | Extended swipe navigation from two tiles to three so that users could reach the third screen. |
| US3.1–Settings-skärm | Bleddan | Turned the third tile into the Settings screen by adding its heading and layout. |
| US1.2B—Departure-Live-Data | Bleddan | Added live Trafiklab departures for Campus Gräsvik and Karlskrona C, with time, line, destination, and status. |
| US3.2B | Alano619 | Added a stop dropdown and linked its selection to the stop ID used when fetching departures. |
| US3.3-Transport-Type | Bleddan | Added the Bus, Train, Ferry, and All options and filtered departures by the selected transport type. |
| US4.2–Manual-Refresh | alindkhudeeda-glitch | Added Refresh buttons on Departures and Settings to fetch data for the current selections. |
| US4.1-Auto-refresh | ahmad4i9480 | Added an LVGL timer that fetches departures every 60 seconds. |
| US4.3-WIFI_data | leonbonstrom-prog | Added the Wi-Fi and live data indicators to Settings and updated them during refreshes and settings changes. |
| US3.4-Save-settings | AlexandrosSalama | Added Save and loaded the stop and transport selections from settings.json on restart. |
| US3.5-Reset-Settings | leonbonstrom-prog | Added Reset to restore the saved selections and refresh the departures. |
| US5.1-Journey-selection-screen | Bleddan | Added the Journey screen heading and arranged the four tiles in a 2×2 swipe layout. |
| Swipe-test-branch | Bleddan | Added arrows and screen names at the edges to show where each swipe leads. |

## Quality assurance strategy

We checked and tested the features together on the device during on-campus development. Using the physical device let us investigate and check the touchscreen behaviour, Wi-Fi access, live Trafiklab data, and whether settings persisted across restarts. When we found a problem, we went through it as a group, fixed it, and repeated the affected check on the board before adding the change to main.

| Requirements | What we checked and tested manually on the ESP32 |
| --- | --- |
| US1.1, US2.1, US3.1 | Start-up information and swipe navigation between Start, Departures, and Settings. |
| US1.2B, US3.2B, US3.3 | The departure information shown after changing the selected stop and transport filter. |
| US3.4, US3.5 | Saving selections, restoring them on restart, and restoring them with Reset after changing the current selections. |
| US4.1, US4.2 | Automatic refresh every 60 seconds and manual refresh from Settings. |
| US4.3 | The Wi-Fi connection and departure data status shown in Settings. |
