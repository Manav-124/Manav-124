<div align="center">

# Manav Patel

**Computer Engineering Technology | Embedded Systems | Hardware Validation**

Working at the intersection of firmware, electronics and software test automation.

`C / Embedded C` · `Python` · `STM32` · `UART / ADC / DMA` · `Linux`

</div>

---

## Featured engineering projects

| Project | Engineering focus | What to try |
| :--- | :--- | :--- |
| **[BenchCheck](https://github.com/Manav-124/benchcheck)** | Python hardware-test automation, measurement limits, fault detection | Run the simulated validation fixture and 10-test suite |
| **[Signal Lab](https://github.com/Manav-124/signal-lab)** | Portable C11 DSP, circular-buffer FIR filtering, RMS and frequency analysis | Compile with strict warnings and run the sensor simulation |
| **[pySerial Bench](https://github.com/Manav-124/pyserial-bench)** | Upstream pySerial fork with a binary serial-loopback diagnostic | Try the virtual serial port and inspect failure-handling tests |

## Engineering labs

Each Python lab includes a sample capture or configuration, expected results and a self-test. Try `python3 lab.py --test` from any lab folder.

| Question | Tools |
| --- | --- |
| Can the clock meet the timing target? | [uart-timing](https://github.com/Manav-124/uart-timing) · [pwm-planner](https://github.com/Manav-124/pwm-planner) · [pulse-meter](https://github.com/Manav-124/Manav-124/tree/main/labs/pulse-meter) |
| Will the bus or buffer fill up? | [can-load](https://github.com/Manav-124/can-load) · [fifo-sizing](https://github.com/Manav-124/fifo-sizing) · [frame-gaps](https://github.com/Manav-124/Manav-124/tree/main/labs/frame-gaps) |
| Are the sensor readings reliable? | [adc-linearity](https://github.com/Manav-124/adc-linearity) · [edge-debounce](https://github.com/Manav-124/edge-debounce) |
| Where does the power go, and when does temperature cross a limit? | [rail-budget](https://github.com/Manav-124/rail-budget) · [soak-watch](https://github.com/Manav-124/Manav-124/tree/main/labs/soak-watch) |

## Technical toolkit

| Area | Technologies and concepts |
| :--- | :--- |
| Firmware | Embedded C, STM32, interrupts, UART, PWM, ADC/DAC, DMA |
| Hardware validation | Test plans, limits, fault isolation, oscilloscopes, multimeters, reproducible diagnostics |
| Software | Python, C, Linux, Git, unit testing, CSV/JSON reporting |

## How I approach engineering

```mermaid
flowchart LR
    A["Define requirements"] --> B["Implement"]
    B --> C["Test & simulate"]
    C --> D["Diagnose failures"]
    D --> E["Document results"]
    D --> B
```

I am interested in embedded firmware, electronics validation, and system integration, especially projects that turn measured data into actionable engineering decisions.

The featured portfolio demos were developed using AI assistance and verified in a software environment; hardware-level deployment and testing are still future work. The pySerial fork retains its original attribution and license. No proprietary employer code or data is included.

---

[Explore all repositories](https://github.com/Manav-124?tab=repositories)
