# 🎮 Multi-File Simulation Project
## Student Instructions

**Duration:** 90 minutes  
**Session:** Day 1 - Session 3 (13:30 - 15:00 PM)  
**Course:** AI Simulation Engineering Training

---

## 📋 Project Overview

### What You'll Build
You will create a **2D Agent-Based Simulation System** where autonomous agents move around an environment, avoid obstacles, and exhibit flocking behavior (like birds flying together).

### Why This Matters
This type of simulation is used in:
- 🏃 Crowd evacuation planning
- 🚗 Traffic flow modeling
- 🤖 Swarm robotics
- 🎮 Video game AI
- 📊 Social behavior modeling

---

## 🎯 Learning Objectives

By the end of this project, you will:
- ✅ Build a complete multi-file Python project using AI tools
- ✅ Understand proper code organization and architecture
- ✅ Implement the classic "Boids" flocking algorithm
- ✅ Practice coordinating multiple interconnected modules
- ✅ Learn to use AI for rapid prototyping and development

---

# 

## 🏗️ Project Structure

Your project will have the following files:

```
simulation_project/
├── config.py          # Configuration parameters
├── utils.py           # Utility functions (math, distance, etc.)
├── agent.py           # Agent class with AI behavior
├── environment.py     # World and obstacle management
├── simulation.py      # Main simulation orchestrator
├── main.py            # Entry point to run the simulation
├── requirements.txt   # Python dependencies
└── tests/             # Unit tests (optional)
    ├── test_agent.py
    ├── test_environment.py
    └── test_utils.py
```

---

## 🚀 Step-by-Step Instructions

### **PART 1: Initial Setup** (5 minutes)

#### 1.1 Create Project Directory
```bash
mkdir simulation_project
cd simulation_project
```

#### 1.2 Open in Your Code Editor
```bash
code .
```
Or open the folder in your preferred editor.

#### 1.3 Start Your AI Assistant
- If using **Claude Code**: Start a new chat session
- If using **Ollama + Aider**: Initialize aider in the project directory

---

### **PART 2: Create Project Structure** (10 minutes)

#### 2.1 Generate Base Files

**Prompt to use:**
```
Create a Python project structure for an agent-based simulation with these files:
- agent.py (Agent class with movement and behavior)
- environment.py (Environment and Obstacle classes)
- simulation.py (Main simulation loop)
- utils.py (Utility functions for vectors and distances)
- config.py (Configuration parameters)
- main.py (Entry point)
- requirements.txt (list numpy as a dependency)

Create each file with appropriate docstrings explaining its purpose, but keep the implementations empty for now.
```

#### 2.2 Verify Structure
After the AI generates the files, check that all 7 files exist.

---

### **PART 3: Build Utility Functions** (10 minutes)

#### 3.1 Implement Mathematical Utilities

**Prompt to use:**
```
In utils.py, implement these utility functions with proper type hints and docstrings:

1. distance(p1: Tuple[float, float], p2: Tuple[float, float]) -> float
   Calculate the Euclidean distance between two points

2. normalize(vector: Tuple[float, float]) -> Tuple[float, float]
   Normalize a 2D vector to unit length (handle zero vector case)

3. limit_magnitude(vector: Tuple[float, float], max_mag: float) -> Tuple[float, float]
   Cap the vector length to a maximum magnitude

4. random_position(width: int, height: int) -> Tuple[float, float]
   Generate a random (x, y) position within the given bounds

5. circle_circle_collision(pos1: Tuple[float, float], radius1: float, 
                          pos2: Tuple[float, float], radius2: float) -> bool
   Check if two circles overlap

Add proper docstrings and type hints to each function.
```

#### 3.2 Test Your Functions
Run quick tests to verify the functions work correctly.

---

### **PART 4: Configure Your Simulation** (5 minutes)

#### 4.1 Set Up Configuration

**Prompt to use:**
```
In config.py, create configuration constants for:

WORLD SETTINGS:
- WORLD_WIDTH = 800
- WORLD_HEIGHT = 600

AGENT SETTINGS:
- NUM_AGENTS = 50
- AGENT_MAX_SPEED = 2.0
- AGENT_PERCEPTION_RADIUS = 50.0
- AGENT_SIZE = 5.0

BEHAVIOR WEIGHTS:
- SEPARATION_WEIGHT = 1.5  (avoid crowding)
- ALIGNMENT_WEIGHT = 1.0   (match direction)
- COHESION_WEIGHT = 1.0    (stay together)
- OBSTACLE_AVOIDANCE_WEIGHT = 2.0

SIMULATION SETTINGS:
- TIME_STEP = 0.016  (60 FPS)
- MAX_ITERATIONS = 1000

OBSTACLE SETTINGS:
- NUM_OBSTACLES = 10
- OBSTACLE_MIN_RADIUS = 20
- OBSTACLE_MAX_RADIUS = 50

Add comments explaining each parameter.
```

---

### **PART 5: Create the Agent Class** (20 minutes)

This is the most complex part! The Agent class implements the "brain" of each agent.

#### 5.1 Implement the Agent Class

**Prompt to use:**
```
In agent.py, implement an Agent class with the following:

ATTRIBUTES:
- position: Tuple[float, float] - current (x, y) position
- velocity: Tuple[float, float] - current (vx, vy) velocity
- max_speed: float - maximum speed limit
- perception_radius: float - how far the agent can "see"
- size: float - agent radius for collision detection

METHODS:

1. __init__(self, x: float, y: float, vx: float = 0, vy: float = 0)
   Initialize the agent at position (x, y) with velocity (vx, vy)

2. get_neighbors(self, agents: List['Agent']) -> List['Agent']
   Return all agents within perception_radius

3. separate(self, neighbors: List['Agent']) -> Tuple[float, float]
   SEPARATION: Steer away from nearby agents to avoid crowding
   - For each neighbor, calculate a force pushing away from them
   - Closer neighbors create stronger forces
   - Return the average separation steering force

4. align(self, neighbors: List['Agent']) -> Tuple[float, float]
   ALIGNMENT: Steer towards the average heading of neighbors
   - Calculate the average velocity of all neighbors
   - Return a steering force towards that average velocity

5. cohere(self, neighbors: List['Agent']) -> Tuple[float, float]
   COHESION: Steer towards the average position of neighbors
   - Calculate the center of mass of neighbors
   - Return a steering force towards that center

6. avoid_obstacles(self, obstacles: List['Obstacle']) -> Tuple[float, float]
   OBSTACLE AVOIDANCE: Steer away from nearby obstacles
   - Check obstacles within a detection range
   - Calculate forces pushing away from obstacles
   - Stronger force when closer to obstacle

7. update(self, agents: List['Agent'], obstacles: List['Obstacle'], dt: float)
   UPDATE: Combine all behaviors and update position
   - Get neighbors
   - Calculate separation, alignment, cohesion forces
   - Calculate obstacle avoidance force
   - Apply behavior weights from config
   - Combine all forces into acceleration
   - Update velocity and position
   - Limit speed to max_speed

Use the utility functions from utils.py and constants from config.py.
Add detailed docstrings explaining the flocking algorithm.
```

#### 5.2 Understanding Flocking Behavior

The three core behaviors (Separation, Alignment, Cohesion) work together:
- **Separation**: "Don't crash into neighbors" → agents maintain personal space
- **Alignment**: "Match my neighbors' direction" → agents move as a group
- **Cohesion**: "Stay with the group" → agents don't wander too far

---

### **PART 6: Build the Environment** (15 minutes)

#### 6.1 Create Environment and Obstacle Classes

**Prompt to use:**
```
In environment.py, implement:

1. Obstacle Class:
   Attributes:
   - position: Tuple[float, float]
   - radius: float
   
   Methods:
   - is_point_inside(self, x: float, y: float) -> bool
     Check if a point is inside the obstacle

2. Environment Class:
   Attributes:
   - width: int
   - height: int
   - obstacles: List[Obstacle]
   
   Methods:
   - __init__(self, width: int, height: int)
     Initialize empty environment
   
   - add_obstacle(self, x: float, y: float, radius: float)
     Add a circular obstacle at (x, y)
   
   - is_position_valid(self, x: float, y: float, radius: float = 0) -> bool
     Check if a position is valid (not inside an obstacle or out of bounds)
   
   - wrap_position(self, x: float, y: float) -> Tuple[float, float]
     Wrap position around boundaries (like Pac-Man edges)
   
   - get_nearby_obstacles(self, x: float, y: float, radius: float) -> List[Obstacle]
     Return obstacles within detection radius

Use the utility functions from utils.py where appropriate.
```

---

### **PART 7: Create the Simulation Orchestrator** (15 minutes)

#### 7.1 Implement the Simulation Class

**Prompt to use:**
```
In simulation.py, implement a Simulation class that orchestrates everything:

ATTRIBUTES:
- environment: Environment
- agents: List[Agent]
- time_elapsed: float
- iteration: int

METHODS:

1. __init__(self, width: int, height: int, num_agents: int)
   - Create environment
   - Spawn agents at random valid positions
   - Add random obstacles

2. add_agent(self, agent: Agent)
   Add an agent to the simulation

3. add_obstacle(self, x: float, y: float, radius: float)
   Add an obstacle to the environment

4. update(self, dt: float = None)
   Main update loop:
   - If dt is None, use TIME_STEP from config
   - Update each agent
   - Wrap agent positions around boundaries
   - Check collisions
   - Increment iteration counter
   - Update time_elapsed

5. get_statistics(self) -> dict
   Return statistics:
   - iteration: current iteration number
   - time_elapsed: simulation time
   - num_agents: agent count
   - avg_speed: average agent speed
   - fps: frames per second (if tracked)

6. reset(self)
   Reset simulation to initial state

Import necessary classes from agent.py, environment.py, and config.py
```

---

### **PART 8: Create the Main Entry Point** (10 minutes)

#### 8.1 Implement main.py

**Prompt to use:**
```
In main.py, create a command-line interface for the simulation:

1. Import necessary modules (argparse, simulation.py, config.py)

2. Create argument parser with options:
   --agents (int): Number of agents (default: NUM_AGENTS from config)
   --obstacles (int): Number of obstacles (default: NUM_OBSTACLES from config)
   --iterations (int): Number of iterations to run (default: MAX_ITERATIONS)
   --stats-interval (int): Print statistics every N iterations (default: 100)
   --no-stats: Disable statistics printing

3. Implement run_simulation(args):
   - Create simulation with specified parameters
   - Run main loop for the specified iterations
   - Print statistics at intervals
   - Show final statistics at the end

4. Add proper error handling and user feedback

5. Make the script executable with: if __name__ == '__main__': main()
```

---

### **PART 9: Testing and Debugging** (15 minutes)

#### 9.1 Run Your Simulation

```bash
python main.py --iterations 500 --stats-interval 100
```

#### 9.2 Expected Output

You should see something like:
```
=== Agent-Based Simulation ===
Agents: 50
Obstacles: 10
Iterations: 500
World: 800x600

Running simulation...
Iteration   100 | Time:   1.60s | Agents:  50 | Avg Speed:  1.87
Iteration   200 | Time:   3.20s | Agents:  50 | Avg Speed:  1.92
Iteration   300 | Time:   4.80s | Agents:  50 | Avg Speed:  1.89
Iteration   400 | Time:   6.40s | Agents:  50 | Avg Speed:  1.91
Iteration   500 | Time:   8.00s | Agents:  50 | Avg Speed:  1.88

Simulation complete!
```

#### 9.3 Troubleshooting

**Common Issues:**

| Problem | Solution |
|---------|----------|
| Agents moving too fast | Reduce AGENT_MAX_SPEED in config.py |
| Agents colliding with obstacles | Increase OBSTACLE_AVOIDANCE_WEIGHT |
| Agents too spread out | Increase COHESION_WEIGHT |
| Agents clumping together | Increase SEPARATION_WEIGHT |
| Import errors | Check file names and imports match exactly |

#### 9.4 Test Different Configurations

Try running with different parameters:
```bash
# More agents
python main.py --agents 100

# More obstacles
python main.py --obstacles 20

# Longer simulation
python main.py --iterations 2000
```

---

## ✅ Success Checklist

Your project is complete when:

- [ ] All 7 core files are created and working
- [ ] Simulation runs without errors for 1000 iterations
- [ ] Agents exhibit flocking behavior (moving together)
- [ ] Agents avoid obstacles
- [ ] Statistics print correctly
- [ ] Code has proper docstrings and type hints
- [ ] You can adjust parameters in config.py and see changes

---

## 🎨 Optional Extensions (If You Finish Early)

### Extension 1: Add Visualization (15 minutes)

**Prompt to use:**
```
Create a visualizer.py file that uses matplotlib to show a real-time animation of the simulation with:
- Agents shown as blue dots
- Agent velocities shown as red arrows
- Obstacles shown as gray circles
- Statistics displayed in the corner

Add a --visualize flag to main.py to enable visualization.
```

Then run:
```bash
pip install matplotlib
python main.py --visualize --iterations 500
```

### Extension 2: Predator-Prey System
Add a Predator class that chases agents, and make agents flee from predators.

### Extension 3: Goal Seeking
Add target points that agents try to reach while maintaining flocking behavior.

### Extension 4: Energy System
Give agents energy that depletes over time and requires them to visit "food" sources.

### Extension 5: Multiple Species
Create different agent types with different behavior weights and colors.

---

## 📚 Understanding the Algorithm

### The Boids Algorithm (Craig Reynolds, 1986)

Your simulation implements one of the most famous algorithms in computer graphics and AI!

**Three Simple Rules Create Complex Behavior:**

1. **Separation** (Personal Space)
   - Avoid crowding nearby flockmates
   - Like people maintaining social distance

2. **Alignment** (Copy Your Neighbors)
   - Steer toward the average heading of neighbors
   - Like fish swimming in the same direction

3. **Cohesion** (Stay With the Group)
   - Move toward the average position of neighbors
   - Like not wanting to be left behind

**The Magic:** When you combine these three simple rules, agents exhibit realistic flocking behavior without any central controller!

---

## 🤔 Reflection Questions

After completing the project, think about:

1. **How did AI help you?**
   - What parts were easy to generate?
   - Where did you need to debug or refine?

2. **Code Organization**
   - Why is separating code into multiple files useful?
   - How do the modules depend on each other?

3. **Algorithm Understanding**
   - Can you explain how flocking emerges from simple rules?
   - What happens if you turn off one of the three behaviors?

4. **Real-World Applications**
   - Where else could this algorithm be used?
   - How would you modify it for traffic simulation?

---

## 📖 Additional Resources

**Original Research:**
- Craig Reynolds' Boids (1986): [red3d.com/cwr/boids](http://www.red3d.com/cwr/boids/)

**Learn More:**
- Steering Behaviors: [red3d.com/cwr/steer](http://www.red3d.com/cwr/steer/)
- Agent-Based Modeling: Introduction to computational social science

**Video Explanations:**
- Search "Boids algorithm" or "flocking simulation" on YouTube

---

## 🎓 What You've Learned

By completing this project, you've:

✅ **Software Engineering**: Multi-file project structure and separation of concerns  
✅ **AI-Assisted Development**: Using AI to rapidly prototype complex systems  
✅ **Algorithm Implementation**: Classic Boids/flocking algorithm  
✅ **Vector Mathematics**: Distance, normalization, force calculations  
✅ **Simulation Design**: Agent-based modeling principles  
✅ **Python Best Practices**: Type hints, docstrings, configuration management  
✅ **Problem Solving**: Debugging and parameter tuning  

---

## 🎯 Grading Rubric (If Applicable)

| Category | Points | Criteria |
|----------|--------|----------|
| **Code Structure** | 20 | All files created with proper organization |
| **Functionality** | 30 | Simulation runs correctly for 1000 iterations |
| **Flocking Behavior** | 25 | Agents exhibit separation, alignment, cohesion |
| **Code Quality** | 15 | Proper docstrings, type hints, comments |
| **Extensions** | 10 | Optional features implemented |
| **Total** | 100 | |

---

## ❓ Getting Help

If you get stuck:

1. **Read the error message carefully** - Most errors tell you exactly what's wrong
2. **Check your imports** - Make sure file names match import statements
3. **Use print statements** - Debug by printing values
4. **Ask your AI assistant** - Paste error messages and ask for help
5. **Ask the instructor** - We're here to help!

---

## 🏆 Challenge: Can You Beat These Benchmarks?

| Metric | Target |
|--------|--------|
| **Completion Time** | Under 90 minutes |
| **Code Lines** | Under 500 total |
| **Average FPS** | Above 60 FPS |
| **Agent Count** | Simulate 200+ agents smoothly |
| **Extensions** | Complete at least 1 extension |

---

**Good luck, and have fun simulating! 🚀**

---

*Project created for AI Simulation Engineering Training*  
*Version 1.0 - Day 1, Session 3*
