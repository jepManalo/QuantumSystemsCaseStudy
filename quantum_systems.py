from enum import Enum

class Action(Enum):
    CONTINUE_FLIGHT = "Continue Flight"
    EMERGENCY_RETURN = "Emergency Return"
    EMERGENCY_LANDING = "Emergency Landing"

BATTERY_LVL = 19
WINDSPEED = 34.9
DIST_TO_HOME_M = 2000

def test_critical_battery():
    actual_result = emergeny_protocol(
        battery=BATTERY_LVL, 
        windspeed=WINDSPEED, 
        dist_to_home=DIST_TO_HOME_M
    )
    print(actual_result)
    assert actual_result == Action.EMERGENCY_RETURN

def emergeny_protocol(battery:int, windspeed:int, dist_to_home:int):
    if battery >= 20:
        return Action.CONTINUE_FLIGHT
    else:
        if windspeed > 35 or dist_to_home > 2000:
            return Action.EMERGENCY_LANDING
        
    return Action.EMERGENCY_RETURN

            