// библиотека для работы с дисплеем
#include <TroykaTextLCD.h>
// создаем объект для работы с дисплеем
TroykaTextLCD lcd;
// Определяем ядро платы Arduino
// для установки рабочего напряжения и
// коэффициента смещения нуля
#if defined(__AVR__)
#define OPERATING_VOLTAGE   5.0
#define ZERO_SHIFT          2.9
#else
#define OPERATING_VOLTAGE   3.3
#define ZERO_SHIFT          1.1
#endif

// Коэффициент перевода напряжения в концентрацию pH
#define CALIBRATION_FACTOR  2.3
 
// Назначаем пин для подключения датчика
constexpr auto pinSensor = A0;
 
void setup() {
  // Открываем Serial-порт
  Serial.begin(9600);
  // устанавливаем количество столбцов и строк экрана
  lcd.begin(16, 2);
  // устанавливаем контрастность в диапазоне от 0 до 63
  lcd.setContrast(27);
  // устанавливаем яркость в диапазоне от 0 до 255
  lcd.setBrightness(255);
}
 
void loop() {
  // Считываем аналоговое значение с датчика кислотности жидкости
  int adcSensor = analogRead(pinSensor);
  // Переводим данные сенсора в напряжение
  float voltageSensor = adcSensor * OPERATING_VOLTAGE / 1023;
  // Конвертируем напряжение в концентрацию pH
  float pHSensor = CALIBRATION_FACTOR * voltageSensor + ZERO_SHIFT;
  // Выводим данные в Serial-порт
  Serial.print("Voltage: ");
  Serial.print(voltageSensor);
  Serial.print(" V");
  Serial.print("\t");
  Serial.print("Value: ");
  Serial.print(pHSensor);
  Serial.println(" pH");
  // устанавливаем курсор в колонку 0, строку 0
  lcd.setCursor(0, 0);
  lcd.print("pH");
  lcd.setCursor(8, 0);
  lcd.print(pHSensor);
  lcd.setCursor(0, 1);
  lcd.print("mV");
  lcd.setCursor(8, 1);
  lcd.print(voltageSensor);
  delay(1000);
}