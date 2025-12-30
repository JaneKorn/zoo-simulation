# Zoo Simulation 🦁🐘🦌

A text-based zoo simulation written in Python using object-oriented programming principles.

## Overview
The simulation models animals living in a zoo over several days.  
Each day is divided into phases (morning, afternoon, night), during which animals eat, move, hunt, rest, sleep, and interact with each other.

The system includes predator–prey behavior, energy management, life/death states, and basic statistics tracking.

## Main Features
- Object-oriented design with inheritance (`Animal`, `Herbivore`, `Predator`)
- Energy-based life cycle (animals can die if energy reaches zero)
- Predator hunting with randomized success
- Daily simulation phases (morning / afternoon / night)
- Visitor interactions (feeding animals)
- Statistics tracking (alive/dead animals, average energy)
- Easy configuration of animal populations

## Project Structure
- `animals.py` – animal classes and behavior
- `visitor.py` – visitor interactions
- `simulation_engine.py` – simulation logic and daily phases
- `animal_generation.py` – helper for generating animal populations
- `main.py` – entry point and user interface

## How to Run
1. Run `main.py`
2. Enter the number of simulation days when prompted
3. Observe the simulation output and statistics

```bash
python main.py