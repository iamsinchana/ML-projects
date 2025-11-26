#include <ESP8266WiFi.h>

#include <ESP8266WebServer.h>

// Replace with your network credentials
const char* ssid = "YOUR WIFI_ID";
const char* password = "YOUR-WIFI_PASSWORD";

ESP8266WebServer server(80);

int GREEN_LED=5;
int RED_LED=4;    

void setup() {
  Serial.begin(115200);

  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);

  // Start with both LEDs off
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(RED_LED, LOW);

  // Connect to Wi-Fi network
  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi...");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("");
  Serial.print("Connected! IP address: ");
  Serial.println(WiFi.localIP());

  // Define HTTP server routes
  server.on("/green", []() {
    digitalWrite(GREEN_LED, HIGH);
    delay(5000);
    digitalWrite(RED_LED, LOW);
    server.send(200, "text/plain", "Green LED ON");
  });

  server.on("/red", []() {
    digitalWrite(RED_LED, HIGH);
    digitalWrite(GREEN_LED, LOW);
    server.send(200, "text/plain", "Red LED ON");
  });

  server.onNotFound([]() {
    server.send(404, "text/plain", "Not found");
  });

  // Start the server
  server.begin();
  Serial.println("HTTP server started.");
}

void loop() {
  server.handleClient(); // Listen for client requests and handle them
}
