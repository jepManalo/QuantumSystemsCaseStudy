from enum import Enum

class Action(Enum):
    CONTINUE_FLIGHT = "Continue Flight"
    EMERGENCY_RETURN = "Emergency Return"
    EMERGENCY_LANDING = "Emergency Landing"

CRITICAL_BATTERY_THRESHOLD = 20
MAX_WIND_KPH = 35
MAX_DISTANCE_M = 2000

LIST_BATTERY_LVL_PERCENT = [19, 20, 21]
LIST_WINDSPEED_KPH = [34.9, 35.0, 35.1]
LIST_DIST_TO_HOME_M = [1999, 2000, 2001]

def test_critical_battery():
    for battery in LIST_BATTERY_LVL_PERCENT:
        for windspeed in LIST_WINDSPEED_KPH:    
            for dist_to_home in LIST_DIST_TO_HOME_M:
                actual_result = emergency_protocol(
                    battery=battery, 
                    windspeed=windspeed, 
                    dist_to_home=dist_to_home
                )
                print(f"battery={battery}, windspeed={windspeed}, dist_to_home={dist_to_home}, actual_result={actual_result}")

                if windspeed > MAX_WIND_KPH or dist_to_home > MAX_DISTANCE_M:
                    expected_result = Action.EMERGENCY_LANDING
                elif battery < CRITICAL_BATTERY_THRESHOLD:
                    expected_result = Action.EMERGENCY_RETURN
                else:
                    expected_result = Action.CONTINUE_FLIGHT
                
                assert actual_result == expected_result, (
                    f"battery={battery}, wind={windspeed}, dist={dist_to_home} "
                    f"expected={expected_result.value}, got={actual_result.value}"
                )

def emergency_protocol(battery, windspeed, dist_to_home):
    # Emergency Landing takes precedence over Emergency Return
    if windspeed > MAX_WIND_KPH or dist_to_home > MAX_DISTANCE_M:
        return Action.EMERGENCY_LANDING
    
    # Emergency Return next if battery is critical
    if battery < CRITICAL_BATTERY_THRESHOLD:
        return Action.EMERGENCY_RETURN
        
    return Action.CONTINUE_FLIGHT