from enum import Enum

class Action(Enum):
    CONTINUE_FLIGHT = "Continue Flight"
    EMERGENCY_RETURN = "Emergency Return"
    EMERGENCY_LANDING = "Emergency Landing"

BATTERY_LVL_PERCENT = 19.9
WINDSPEED_KPH = 35
DIST_TO_HOME_M = 2000

def test_critical_battery():
    """
    Verify Emergency Return when:
    - Battery < 20%
    - Distance <= 2km
    - Wind <= 35 km/h
    - No Emergency Landing condition satisfied
    """
    actual_result = emergency_protocol(
        battery=BATTERY_LVL_PERCENT, 
        windspeed=WINDSPEED_KPH,
        dist_to_home=DIST_TO_HOME_M
    )

    assert actual_result == Action.EMERGENCY_RETURN, f"Expected EMERGENCY_RETURN, got {actual_result.value}"

def emergency_protocol(battery: float, windspeed: float, dist_to_home: float) -> Action:
    # Emergency Landing takes precedence over Emergency Return
    if windspeed > 35 or dist_to_home > 2000:
        return Action.EMERGENCY_LANDING
    
    # Emergency Return if battery is critical
    if battery < 20:
        return Action.EMERGENCY_RETURN
        
    return Action.CONTINUE_FLIGHT