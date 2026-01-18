import os
import json
from brain import Brain

def test_brain_logic():
    print("Testing Brain Logic...")
    if os.path.exists("brain.json"):
        os.remove("brain.json")
    
    b = Brain()
    
    # Mock Detection: A "Goblin" at (100, 100)
    # User clicks at (110, 90). Offset is (+10, -10).
    detections = [{
        'class_name': 'goblin',
        'center': (100, 100),
        'bbox': (90, 90, 110, 110),
        'conf': 0.9
    }]
    
    print("1. Testing Learning...")
    # Click at 110, 90
    learned = b.learn(detections, 110, 90)
    assert learned, "Brain failed to learn from valid click"
    
    # Reload to verify persistence
    b2 = Brain()
    assert 'goblin' in b2.rules, "Rule not saved/loaded"
    rule = b2.rules['goblin']
    assert rule['action'] == 'click', "Wrong action"
    # Floating point comparison
    assert abs(rule['offset'][0] - 10) < 1, f"Wrong offset X: {rule['offset'][0]}"
    assert abs(rule['offset'][1] - (-10)) < 1, f"Wrong offset Y: {rule['offset'][1]}"
    print("   -> Learning Learned OK.")
    
    print("2. Testing Decision...")
    # Now, Goblin appears at (200, 200).
    # Bot should click at (200+10, 200-10) = (210, 190)
    new_detections = [{
        'class_name': 'goblin',
        'center': (200, 200),
        'bbox': (190, 190, 210, 210),
        'conf': 0.95
    }]
    
    action = b2.decide(new_detections)
    assert action is not None, "Brain returned No Action"
    tx, ty = action
    assert tx == 210, f"Wrong target X: {tx}"
    assert ty == 190, f"Wrong target Y: {ty}"
    print(f"   -> Decision OK. Target: {action}")
    
    print("3. Testing Unkown Object...")
    # Dragon appears. No rule.
    unk_detections = [{
        'class_name': 'dragon',
        'center': (300, 300),
        'bbox': (290, 290, 310, 310),
        'conf': 0.95
    }]
    action_unk = b2.decide(unk_detections)
    assert action_unk is None, "Brain acted on unknown object"
    print("   -> Ignored unknown object OK.")
    
    print("All Logic Tests Passed.")

if __name__ == "__main__":
    test_brain_logic()
