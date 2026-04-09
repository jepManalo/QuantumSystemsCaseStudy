from enum import Enum

class Action(Enum):
    CONTINUE_FLIGHT = "Continue Flight"
    EMERGENCY_RETURN = "Emergency Return"
    EMERGENCY_LANDING = "Emergency Landing"

LIST_BATTERY_LVL = [19, 20, 21]
LIST_WINDSPEED = [34.9, 35.0, 35.1]
LIST_DIST_TO_HOME_M = [1999, 2000, 2001]

def test_critical_battery():
    for battery in LIST_BATTERY_LVL:
        for windspeed in LIST_WINDSPEED:    
            for dist_to_home in LIST_DIST_TO_HOME_M:
                actual_result = emergeny_protocol(
                    battery=battery, 
                    windspeed=windspeed, 
                    dist_to_home=dist_to_home
                )
                print(f"battery={battery}, windspeed={windspeed}, dist_to_home={dist_to_home}, actual_result={actual_result}")

                if battery >= 20:
                    expected_result = Action.CONTINUE_FLIGHT
                else:
                    if windspeed > 35 or dist_to_home > 2000:
                        expected_result = Action.EMERGENCY_LANDING
                    else:
                        expected_result = Action.EMERGENCY_RETURN
                
                assert actual_result == expected_result

def emergeny_protocol(battery, windspeed, dist_to_home):
    if battery >= 20:
        return Action.CONTINUE_FLIGHT
    else:
        if windspeed > 35 or dist_to_home > 2000:
            return Action.EMERGENCY_LANDING
        
    return Action.EMERGENCY_RETURN

            