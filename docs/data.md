# Data and telemetry model

Status: conceptual record format; no firmware or database is implemented.

## Prototype test record

- `test_id`: stable identifier
- `date_time`: ISO 8601 timestamp with timezone
- `operator`: person conducting the test
- `hardware`: manufacturer, exact SKU, revision, installed options
- `software`: OS name/version/build fingerprint, app versions
- `setup`: ambient temperature, brightness, network state, connected peripherals, enclosure state
- `procedure`: repeatable test instructions and equipment
- `measurements`: named values with units and measurement method
- `expected`: criterion and provenance/source
- `result`: pass / fail / inconclusive / not run
- `notes`: anomalies, limitations, evidence path

## Runtime measurement record

- `scenario`: idle / clock / audio / video / local model / charging combination
- `brightness_level`: measured or configured setting
- `network_state`: Wi-Fi/Bluetooth state and signal context
- `start_state`: cell state and charge conditions
- `elapsed_duration`: measured time
- `energy_or_current`: measured method and units
- `shutdown_threshold`: exact condition
- `repeat_index`: repeat number

## Battery UI fields (only after instrumentation exists)

- `state_of_charge_percent`: fuel-gauge estimate with source and calibration date
- `battery_voltage_v`: measured voltage
- `battery_current_ma`: measured direction and magnitude
- `battery_temperature_c`: sensor position identified
- `runtime_estimate_minutes`: model, current workload assumption, confidence/limits
- `charging_state`: charging / full / discharging / unknown

Never store Apple, Google, or other account passwords/tokens in test data or Git. Redact device identifiers if logs are shared. Treat runtime as an estimate until validated against repeated tests.
