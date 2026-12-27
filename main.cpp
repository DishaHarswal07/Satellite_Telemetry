
#include <iostream>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <sstream>
#include <string>
using namespace std;

// Global sensor variables
double batteryVoltage;
double temperature;
double solarPower;
double signalStrength;

// Function declarations
void generateTelemetry();
void displayTelemetry();
void checkSatelliteHealth();

// Function 1: Generate sensor readings
void generateTelemetry() {
    batteryVoltage = 10 + (rand() % 6);
    temperature = 20 + (rand() % 31);
    solarPower = rand() % 101;
    signalStrength = -100 + (rand() % 71);
}

// Function 2: Display sensor readings
void displayTelemetry() {
    cout << "\n==============================\n";
    cout << "   SATELLITE TELEMETRY SYSTEM\n";
    cout << "==============================\n";

    cout << "\nSatellite ID: SAT-01";
    cout << "\nMission Status: ACTIVE";

    cout << "\n\n--- SENSOR READINGS ---\n";
    cout << "Battery Voltage: " << batteryVoltage << " V\n";
    cout << "Temperature: " << temperature << " C\n";
    cout << "Solar Power: " << solarPower << " W\n";
    cout << "Signal Strength: " << signalStrength << " dBm\n";
}

// Function 3: Check satellite health
void checkSatelliteHealth() {
    cout << "\n--- SATELLITE HEALTH REPORT ---\n";

    // Battery check
    if (batteryVoltage < 11) {
        cout << "Battery: LOW BATTERY WARNING\n";
    } else {
        cout << "Battery: NORMAL\n";
    }

    // Temperature check
    if (temperature > 40) {
        cout << "Temperature: HIGH TEMPERATURE WARNING\n";
    } else {
        cout << "Temperature: NORMAL\n";
    }

    // Signal check
    if (signalStrength < -80) {
        cout << "Communication: WEAK SIGNAL\n";
    } else if (signalStrength <= -50) {
        cout << "Communication: ACCEPTABLE\n";
    } else {
        cout << "Communication: STRONG SIGNAL\n";
    }

    // Overall status
    if (batteryVoltage < 11 || temperature > 40 ||
        signalStrength < -80) {
        cout << "\nOVERALL STATUS: WARNING\n";
    } else {
        cout << "\nOVERALL STATUS: ALL SYSTEMS NORMAL\n";
    }
}

// Main function

int main() {
    srand(time(0));

    int startCycle = 1;
    bool writeHeader = false;

    // Check existing CSV file
    ifstream existingFile("telemetry.csv");

    if (!existingFile || existingFile.peek() == EOF) {
        writeHeader = true;
    }
    else {
        string line;

        // Skip CSV header
        getline(existingFile, line);

        // Read existing records
        while (getline(existingFile, line)) {
            stringstream row(line);
            string cycleText;

            getline(row, cycleText, ',');

            if (!cycleText.empty()) {
                startCycle = stoi(cycleText) + 1;
            }
        }
    }

    existingFile.close();

    // Open file in append mode
    ofstream logFile("telemetry.csv", ios::app);

    if (!logFile) {
        cout << "Error opening telemetry file!";
        return 1;
    }

    // Write header only when needed
    if (writeHeader) {
        logFile << "Cycle,Battery,Temperature,SolarPower,SignalStrength\n";
    }

    // Generate five new cycles
    for (int cycle = startCycle; cycle < startCycle + 5; cycle++) {

        cout << "\n\nMONITORING CYCLE: " << cycle << endl;

        generateTelemetry();

        logFile << cycle << ","
                << batteryVoltage << ","
                << temperature << ","
                << solarPower << ","
                << signalStrength << "\n";

        displayTelemetry();
        checkSatelliteHealth();
    }

    logFile.close();

    cout << "\nTelemetry data saved successfully!";

    return 0;
}

