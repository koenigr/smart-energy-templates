# Smart Energy Hackathon Prep

Preparation repo for a **Smart Energy** hackathon in March 2027.

## Purpose

Do the groundwork before the event, so that hackathon time goes into the idea instead of the setup.

- **Templates:** reusable starting points that run out of the box
- **AI practice:** learn to use AI tools for planning, coding, debugging and documentation
- **Experiments:** small prototypes to try out technologies and ideas around smart energy
- **Notes:** collected knowledge, links and lessons learned

## Planned structure

```
.
├── templates/     # Starter projects
├── experiments/   # Small, throwaway prototypes
├── ai-practice/   # Prompts, workflows, what worked and what didn't
└── docs/          # Notes on smart energy topics and tools
```

## Principles

- Keep it small and simple
- Every template has a short README with setup steps
- No secrets or API keys in the repo

## Preparation todo

### Basics
- [ ] Power vs. energy, load profiles, self-consumption, peak shaving
- [ ] Demand response and flexibility
- [ ] §14a EnWG and dynamic tariffs
- [ ] Smart meter gateway and market roles
- [ ] Security and privacy of energy data

### Protocols and tools
- [ ] MQTT, REST/JSON
- [ ] Modbus with a simulated inverter or meter
- [ ] Overview: EEBUS, OCPP, SunSpec, Matter
- [ ] Try evcc, OpenEMS, Home Assistant
- [ ] Node-RED, InfluxDB, Grafana, Docker
- [ ] Python: pandas, scikit-learn, pvlib

### Data
- [ ] SMARD
- [ ] ENTSO-E Transparency Platform
- [ ] Open-Meteo

### Templates
- [ ] MQTT → InfluxDB → Grafana with simulated data
- [ ] Modbus reader
- [ ] Simple optimizer (charge when prices are low)

## Likely hackathon challenges

- [ ] **PV and load forecasting** (pvlib, LightGBM, baseline comparison)
- [ ] **Smart charging and heat pump scheduling** (PuLP, cvxpy, model predictive control)
- [ ] **§14a power limitation** (split a limit between devices, fail-safe behavior)
- [ ] **Neighborhood grid congestion** (pandapower)
- [ ] **Energy sharing and communities** (allocation, billing, fairness)
- [ ] **Virtual power plant** (coordinate many batteries)
- [ ] **Device disaggregation / NILM** (signal processing, ML)
- [ ] **Anomaly detection** (PV faults, standby waste, heat pump failures)
- [ ] **Energy IoT security** (Modbus, MQTT, manipulated commands)
- [ ] **Edge AI** (TensorFlow Lite Micro, STM32Cube.AI)
- [ ] **Energy assistant** (LLM on real consumption data)
