from controller import Supervisor

# Initialize supervisor
supervisor = Supervisor()
timestep = int(supervisor.getBasicTimeStep())

# Test: Can we access our nodes?
robot_node = supervisor.getFromDef("ROBOT")
target_node = supervisor.getFromDef("TARGET")

if robot_node and target_node:
    print("✓ Setup successful!")
    print(f"  Robot found at: {robot_node.getPosition()}")
    print(f"  Target found at: {target_node.getPosition()}")
    
    # Test moving the target
    trans_field = target_node.getField("translation")
    current_pos = trans_field.getSFVec3f()
    print(f"  Target can be moved: {current_pos}")
    
else:
    print("✗ Setup error!")
    if not robot_node:
        print("  Missing: ROBOT (check DEF name on E-puck)")
    if not target_node:
        print("  Missing: TARGET (check DEF name on Solid)")

# Run one simulation step
supervisor.step(timestep)
print("✓ Simulation step successful!")