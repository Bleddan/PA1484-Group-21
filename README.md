# PA1484 – Software Development - Project development: Project end

## Introduction
**What the system does:** 
The system connects with the internet via Wi-Fi to retrieve and display real time transport departure data such as departure time, line numbers, destinations and has real time updates.

**What problem it solves:** 
It gives commuters the ability to see a quick overview over the upcoming departures from a specific station while using live data.  

**Technologies used:** 
 The project runs on an LILYGO ESP32 microcontroller that is equipped with a touchscreen.

**What the main functionality is:**
The project’s functionality is to develop an app on ESP32 that displays public departure information in the region of Karlskrona. The system is to be interactable through the ESP32 and should include touchscreen navigation, retrieve live data from Trafiklab and have user settings configured.


## Getting started

## Prerequisites and installation
To start this project, you must be logged in to Github to access all teaching materials and save your code on. Next, you need to install the PlatformIO library, which is a cross-platform system used to configure, build, upload, and debug code to microcontrollers and development boards like via VS Code. The project will then require a LILYGO ESP32-S3 development board with a screen that has a touch function.
When this is done, we need to create a public repository that contains a skeleton model for the code, as well as create a project in Github that will be used during the work. 


## Building and running
The project uses the firmware and PlatformIO setup provided by the course. Our application code is in project/main.py. Connect the ESP32 via USB, open the project in VS Code, and select Deploy complete project in PlatformIO. If the app does not start after uploading, press RST to restart the board. 

Swipe from Start to Departures, then to Settings to select a stop and a transport type. Departures update every 60 seconds or when you tap Refresh. Use Save to keep your selections after a restart and Reset to restore the saved selections. 



## Features
- [x] US1.1: As a user, I want to see a starting screen displaying the project name, current program version, group number, and members' names.
~~- [x] US1.2: As a user, I want to see a departure screen showing demo public transport departure data for Campus Gräsvik and Karlskrona Centralstation.~~
- [x] US1.2B: As a user, I want to see the departure screen showing departure data: departure time, line, destination, and departure status for any destinations in Karlskrona using live data from Trafiklab.
- [x] US2.1: As a user, I want to navigate between different screens by sliding a finger over the touchscreen.
~~- [x] US3.2: As a user, I want to select different stops from US1.2.~~
~~- [x] US3.2B: As a user, I want to select different stops from US1.2B.~~
- [x] US3.2C: As a user, I want to search and select different stops for US1.2B.
- [x] US3.3: As a user, I want to select a transport type (bus, train, ferry, and all) using a dropdown.
- [x] US3.4: As a user, I want to save my current settings as the default and have them restored when the device restarts.
- [x] US3.5: As a user, I want to reset my current settings to the stored default settings.
- [x] US4.1: As a user, I want the live departure data to update automatically in 60 seconds.
~~- [x] US4.2: As a user, I want to manually refresh the departure data.~~
- [x] US4.2B: As a user, I want to manually refresh the departure data with a button in the settings screen.
- [x] US4.3: As a user, I want to see the current Wi-Fi connection and live data status on the settings screen.
- [ ] US5.1: As a user, I want to access a journey selection screen.
~~- [ ] US5.2: As a user, I want to select a starting stop and a final destination stop.~~
- [ ] US5.2B: As a user, I want to search for and select a starting stop and a final destination stop for US5.3.
~~- [ ] US5.3: As a user, I want to see the top 5 matching journeys that show the departure time for each intermediate stop where I must change transportation.~~
- [ ] US5.3B: As a user, I want to see the top matching journey, based on arrival time to the final destination, that shows the departure time for each intermediate stop where I must change transportation.

## Attribution
Real time data was taken from Trafiklab (https://www.trafiklab.se/sv/api/our-apis/trafiklab-realtime-apis/) 
