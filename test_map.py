
import os
import sys
import json
import tempfile
import urllib.request
import urllib.error

from PySide6.QtCore import (
    QUrl, Slot, QObject, QFile, QIODevice
)

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton
)

from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebChannel import QWebChannel


# ==========================================
# CONNECT PYTHON WITH GOOGLE MAPS JAVASCRIPT
# ==========================================

class MapBridge(QObject):

    def __init__(self, window):
        super().__init__()
        self.window = window

    @Slot(str, float, float)
    def locationSelected(self, mode, latitude, longitude):

        print("\nGetting address from Google...")

        address = self.window.reverse_geocode(
            latitude,
            longitude
        )

        if not address:
            self.window.status_label.setText(
                f"Could not retrieve the {mode} address. "
                "Check the terminal for details."
            )
            return

        location = {
            "address": address,
            "latitude": latitude,
            "longitude": longitude
        }

        if mode == "pickup":

            self.window.pickup_location = location
            self.window.pickup_confirmed = False

            self.window.pickup_label.setText(
                f"Pickup: {address}\n"
                f"Latitude: {latitude:.6f} | "
                f"Longitude: {longitude:.6f}"
            )

            self.window.pickup_status.setText(
                "Pickup: Waiting for confirmation"
            )

        elif mode == "dropoff":

            self.window.dropoff_location = location
            self.window.dropoff_confirmed = False

            self.window.dropoff_label.setText(
                f"Drop-off: {address}\n"
                f"Latitude: {latitude:.6f} | "
                f"Longitude: {longitude:.6f}"
            )

            self.window.dropoff_status.setText(
                "Drop-off: Waiting for confirmation"
            )

        # A changed location must be confirmed again.
        self.window.use_locations_button.setEnabled(False)

        print("Location selected!")
        print("Type:", mode)
        print("Address:", address)
        print("Latitude:", latitude)
        print("Longitude:", longitude)


# ==========================================
# MAIN GOOGLE MAPS WINDOW
# ==========================================

class MapWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "TAXIGO - Select Your Journey"
        )

        self.resize(1100, 850)

        # Selected locations
        self.pickup_location = None
        self.dropoff_location = None

        self.pickup_confirmed = False
        self.dropoff_confirmed = False

        # File path for transferring locations to Tkinter
        if len(sys.argv) > 1:
            self.output_path = sys.argv[1]
        else:
            self.output_path = os.path.join(
                tempfile.gettempdir(),
                "taxigo_selected_locations.json"
            )

        # Read Demo API key from environment
        self.api_key = os.environ.get(
            "GOOGLE_MAPS_API_KEY"
        )

        if not self.api_key:
            raise ValueError(
                "Google Maps API key not found."
            )

        # Main window
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        layout = QVBoxLayout(central_widget)

        # Heading
        heading = QLabel(
            "TAXIGO - Select Your Journey"
        )

        heading.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
            color: #101827;
            padding: 10px;
        """)

        layout.addWidget(heading)

        self.status_label = QLabel(
            "Step 1: Select your pickup location."
        )

        layout.addWidget(self.status_label)

        # Selection buttons
        selection_layout = QHBoxLayout()

        self.pickup_button = QPushButton(
            "Select Pickup Location"
        )

        self.dropoff_button = QPushButton(
            "Select Drop-off Location"
        )

        selection_layout.addWidget(self.pickup_button)
        selection_layout.addWidget(self.dropoff_button)

        layout.addLayout(selection_layout)

        self.pickup_button.clicked.connect(
            self.select_pickup
        )

        self.dropoff_button.clicked.connect(
            self.select_dropoff
        )

        # Pickup details
        self.pickup_label = QLabel(
            "Pickup: Not selected"
        )

        self.pickup_label.setWordWrap(True)
        layout.addWidget(self.pickup_label)

        self.confirm_pickup_button = QPushButton(
            "Confirm Pickup Location"
        )

        layout.addWidget(self.confirm_pickup_button)

        self.pickup_status = QLabel(
            "Pickup: Not confirmed"
        )

        layout.addWidget(self.pickup_status)

        self.confirm_pickup_button.clicked.connect(
            self.confirm_pickup
        )

        # Drop-off details
        self.dropoff_label = QLabel(
            "Drop-off: Not selected"
        )

        self.dropoff_label.setWordWrap(True)
        layout.addWidget(self.dropoff_label)

        self.confirm_dropoff_button = QPushButton(
            "Confirm Drop-off Location"
        )

        layout.addWidget(self.confirm_dropoff_button)

        self.dropoff_status = QLabel(
            "Drop-off: Not confirmed"
        )

        layout.addWidget(self.dropoff_status)

        self.confirm_dropoff_button.clicked.connect(
            self.confirm_dropoff
        )

        # ==================================
        # NEW: FINAL LOCATION TRANSFER BUTTON
        # ==================================

        self.use_locations_button = QPushButton(
            "USE THESE LOCATIONS"
        )

        self.use_locations_button.setEnabled(False)

        self.use_locations_button.setStyleSheet("""
            QPushButton {
                background-color: #16a34a;
                color: white;
                font-size: 14px;
                font-weight: bold;
                padding: 12px;
                border-radius: 6px;
            }

            QPushButton:disabled {
                background-color: #94a3b8;
                color: #e2e8f0;
            }

            QPushButton:hover:!disabled {
                background-color: #15803d;
            }
        """)

        layout.addWidget(self.use_locations_button)

        self.use_locations_button.clicked.connect(
            self.use_locations
        )

        # Google Maps browser
        self.map_view = QWebEngineView()
        layout.addWidget(self.map_view)

        # Connect Python and JavaScript
        self.bridge = MapBridge(self)

        self.channel = QWebChannel()
        self.channel.registerObject(
            "bridge",
            self.bridge
        )

        self.map_view.page().setWebChannel(
            self.channel
        )

        # ==================================
        # GOOGLE MAPS HTML
        # ==================================

        self.html = """
        <!DOCTYPE html>
        <html>

        <head>

            <meta charset="UTF-8">

            <title>TAXIGO Map</title>

            <style>
                html, body, #map {
                    height: 100%;
                    width: 100%;
                    margin: 0;
                    padding: 0;
                }
            </style>

            <!-- QWEBCHANNEL_SCRIPT -->

            <script>

                let map;
                let pythonBridge;

                let pickupMarker = null;
                let dropoffMarker = null;

                let selectedMode = "pickup";

                function initMap() {

                    map = new google.maps.Map(
                        document.getElementById("map"),
                        {
                            center: {
                                lat: 27.7172,
                                lng: 85.3240
                            },
                            zoom: 13
                        }
                    );

                    new QWebChannel(
                        qt.webChannelTransport,
                        function(channel) {

                            pythonBridge =
                                channel.objects.bridge;

                            console.log(
                                "Python bridge connected!"
                            );

                        }
                    );

                    // Detect map clicks
                    map.addListener("click", function(event) {

                        const position = event.latLng;

                        if (selectedMode === "pickup") {

                            if (!pickupMarker) {

                                pickupMarker =
                                    new google.maps.Marker({
                                        map: map,
                                        draggable: true,
                                        label: "P",
                                        title: "Pickup Location"
                                    });

                                pickupMarker.addListener(
                                    "dragend",
                                    function() {
                                        sendLocation(
                                            pickupMarker.getPosition(),
                                            "pickup"
                                        );
                                    }
                                );
                            }

                            pickupMarker.setPosition(position);

                        } else {

                            if (!dropoffMarker) {

                                dropoffMarker =
                                    new google.maps.Marker({
                                        map: map,
                                        draggable: true,
                                        label: "D",
                                        title: "Drop-off Location"
                                    });

                                dropoffMarker.addListener(
                                    "dragend",
                                    function() {
                                        sendLocation(
                                            dropoffMarker.getPosition(),
                                            "dropoff"
                                        );
                                    }
                                );
                            }

                            dropoffMarker.setPosition(position);
                        }

                        sendLocation(position, selectedMode);

                    });
                }

                // Change selection mode
                function setSelectionMode(mode) {

                    selectedMode = mode;

                    console.log(
                        "Selection mode:",
                        mode
                    );
                }

                // Send coordinates to Python
                function sendLocation(position, mode) {

                    if (pythonBridge) {

                        pythonBridge.locationSelected(
                            mode,
                            position.lat(),
                            position.lng()
                        );

                    } else {

                        console.error(
                            "Python bridge is not connected."
                        );
                    }
                }

            </script>

        </head>

        <body>

            <div id="map"></div>

            <script
                src="https://maps.googleapis.com/maps/api/js?key=API_KEY_HERE&callback=initMap"
                async defer>
            </script>

        </body>

        </html>
        """

        # Load Qt WebChannel JavaScript
        channel_file = QFile(
            ":/qtwebchannel/qwebchannel.js"
        )

        if not channel_file.open(
            QIODevice.OpenModeFlag.ReadOnly |
            QIODevice.OpenModeFlag.Text
        ):
            raise RuntimeError(
                "Could not load Qt WebChannel JavaScript."
            )

        channel_js = bytes(
            channel_file.readAll()
        ).decode("utf-8")

        channel_file.close()

        self.html = self.html.replace(
            "<!-- QWEBCHANNEL_SCRIPT -->",
            "<script>\n" + channel_js + "\n</script>"
        )

        # Insert Demo API key for map rendering
        self.html = self.html.replace(
            "API_KEY_HERE",
            self.api_key
        )

        self.map_view.setHtml(
            self.html,
            QUrl("https://localhost/")
        )

    # ==================================
    # REVERSE GEOCODING
    # ==================================

    def reverse_geocode(self, latitude, longitude):

        url = (
            "https://geocode.googleapis.com/v4/geocode/location/"
            f"{latitude},{longitude}"
        )

        request = urllib.request.Request(
            url,
            headers={
                "X-Goog-Api-Key": self.api_key
            }
        )

        try:

            with urllib.request.urlopen(
                request,
                timeout=15
            ) as response:

                data = json.loads(
                    response.read().decode("utf-8")
                )

            results = data.get("results", [])

            if results:

                address = results[0].get(
                    "formattedAddress"
                )

                if address:
                    return address

            print("Google returned no address.")
            print(data)

            return None

        except urllib.error.HTTPError as error:

            error_details = error.read().decode(
                "utf-8",
                errors="replace"
            )

            print("Google API HTTP Error:", error.code)
            print("Details:", error_details)

            return None

        except Exception as error:

            print("Geocoding Error:", error)

            return None

    # ==================================
    # SELECT PICKUP LOCATION
    # ==================================

    def select_pickup(self):

        self.status_label.setText(
            "Pickup mode: Click the map to select pickup."
        )

        self.map_view.page().runJavaScript(
            "setSelectionMode('pickup')"
        )

    # ==================================
    # SELECT DROP-OFF LOCATION
    # ==================================

    def select_dropoff(self):

        self.status_label.setText(
            "Drop-off mode: Click the map to select destination."
        )

        self.map_view.page().runJavaScript(
            "setSelectionMode('dropoff')"
        )

    # ==================================
    # CONFIRM PICKUP
    # ==================================

    def confirm_pickup(self):

        if not self.pickup_location:

            self.status_label.setText(
                "Please select a pickup location first."
            )

            return

        self.pickup_confirmed = True

        self.pickup_status.setText(
            "Pickup: CONFIRMED"
        )

        self.use_locations_button.setEnabled(
            self.pickup_confirmed and self.dropoff_confirmed
        )

        print("\nPickup location confirmed!")
        print(self.pickup_location)

    # ==================================
    # CONFIRM DROP-OFF
    # ==================================

    def confirm_dropoff(self):

        if not self.dropoff_location:

            self.status_label.setText(
                "Please select a drop-off location first."
            )

            return

        self.dropoff_confirmed = True

        self.dropoff_status.setText(
            "Drop-off: CONFIRMED"
        )

        self.use_locations_button.setEnabled(
            self.pickup_confirmed and self.dropoff_confirmed
        )

        print("\nDrop-off location confirmed!")
        print(self.dropoff_location)

    # ==================================
    # NEW: TRANSFER LOCATIONS TO TKINTER
    # ==================================

    def use_locations(self):

        if not self.pickup_confirmed or not self.dropoff_confirmed:

            self.status_label.setText(
                "Please confirm both locations first."
            )

            return

        if (
            self.pickup_location["latitude"]
            == self.dropoff_location["latitude"]
            and
            self.pickup_location["longitude"]
            == self.dropoff_location["longitude"]
        ):

            self.status_label.setText(
                "Pickup and drop-off cannot be the same location."
            )

            return

        data = {
            "pickup": self.pickup_location,
            "dropoff": self.dropoff_location
        }

        try:

            with open(
                self.output_path,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    data,
                    file,
                    indent=4
                )

            print("\nLocations successfully transferred!")
            print("Output file:", self.output_path)

            self.close()

        except Exception as error:

            print("Error saving locations:", error)

            self.status_label.setText(
                "Could not transfer locations. Please try again."
            )


# ==========================================
# RUN APPLICATION
# ==========================================

if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MapWindow()
    window.show()

    sys.exit(app.exec())
