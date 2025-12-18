
#include <Keypad.h>

int sw1 = 2;
int cont = A6;

const byte ROWS = 2;
const byte COLS = 2;

char hexaKeys[ROWS][COLS] = {
  {'A', 'B'},
  {'C', 'D'},
};

byte rowPins[ROWS] = { 10, 7};
byte colPins[COLS] = { 9, 8};

Keypad customKeypad = Keypad(makeKeymap(hexaKeys), rowPins, colPins, ROWS, COLS);

void setup() {
  Serial.begin(9600);
  pinMode(sw1, INPUT);

}

void loop() {
  char customKey = customKeypad.getKey();
  if (customKey) {
    Serial.println(customKey);
  }


  //Action Switch
  switch_1();
  controller_1();
}

int SW = 0;
void switch_1() {
  int SW3c = digitalRead(sw1);
  if ( SW != SW3c)
  {
    if (SW3c == 1) {
      Serial.println("SW-1");
    }
    else {
      Serial.println("SW-0");
    }
    SW = SW3c;
  }
}


int conc = 0;
void controller_1() {
  int ptp = 10;
  int pos = analogRead(cont);
  pos = map(pos, 0, 1023, 0, 270);
//  Serial.println(pos);
  //if (pos != conc) {
  if ((conc - ptp < pos and pos < conc + ptp) == 0) {
    if (conc < pos) {
      Serial.println("CONT-HIGH");
    }
    else {
      Serial.println("CONT-LOW");
    }
    conc = pos;
  }
}
