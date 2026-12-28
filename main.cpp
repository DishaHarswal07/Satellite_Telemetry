
#include <iostream>
#include <cstdlib>
#include <ctime>
#include <fstream>
#include <sstream>
#include <string>
#include <windows.h>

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

    ifstream existingFile("telemetry.csv");

    if (!existingFile || existingFile.peek() == EOF) {
        writeHeader = true;
    } else {
        string line;
        while (getline(existingFile, line)) {
            if (line.empty() || line.find("Timestamp") == 0)
                continue;

            stringstream ss(line);
            string timestamp, cycleText;

            getline(ss, timestamp, ',');
            getline(ss, cycleText, ',');

            try {
                startCycle = stoi(cycleText) + 1;
            } catch (...) {
                continue;
            }
        }
    }

    existingFile.close();

    ofstream logFile("telemetry.csv", ios::app);

    if (!logFile) {
        cout << "Error opening telemetry.csv\n";
        return 1;
    }

    if (writeHeader) {
        logFile << "Timestamp,Cycle,Battery,Temperature,SolarPower,SignalStrength\n";
    }

    logFile.close();

    int cycle = startCycle;

    while (true) {
        generateTelemetry();
        displayTelemetry();
        checkSatelliteHealth();

        time_t now = time(0);
        tm* localTime = localtime(&now);

        char timestamp[30];
        strftime(timestamp, sizeof(timestamp),
                 "%Y-%m-%d %H:%M:%S", localTime);

        ofstream outputFile("telemetry.csv", ios::app);

        outputFile << timestamp << ","
                   << cycle << ","
                   << batteryVoltage << ","
                   << temperature << ","
                   << solarPower << ","
                   << signalStrength << "\n";

        outputFile.close();

        cycle++;

        cout << "\nNext telemetry reading in 5 seconds...\n";
Sleep (5000)   ;
 }

    return 0;
}



