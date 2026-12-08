import requests



def get_race(year,round_number):
    url=f"https://api.jolpi.ca/ergast/f1/{year}/{round_number}/results.json"
    response=requests.get(url,timeout=10)
    response.raise_for_status()
    data=response.json()
    races=data["MRData"]["RaceTable"]["Races"]
    if not races:
        raise ValueError(f"No race found for year {year} and round {round_number}")
    return races[0]

def print_results(race):
    print(race["raceName"])
    for result in race["Results"]:
        position = result["position"]
        name = result["Driver"]["familyName"]
        team = result["Constructor"]["name"]
        status=result["status"]
        pos_text=result["positionText"]
        laps=int(result["laps"])
        state=race_state(result)
        grid=int(result['grid'])
        change=grid-int(position)
        if state=="DNS":
            summary=f"DNS {status}"
        elif state=="DSQ":
            summary=f"DSQ {status}"
        elif state=="DNF":
            summary=f"DNF {status}"
        elif change>0:
           summary=f"gained {change} positions"
        elif change<0:
            summary=f"lost {-change} positions"
        else:
            summary="no change"
        print(f"{position} {name} {team} | started {grid} | {summary} | {laps} laps | {pos_text}")

def find_driver(race,code):
    for result in race["Results"]:
        if result["Driver"]["code"]==code:
            return result


def compare_driver(race,code_a,code_b):
    a=find_driver(race,code_a)
    b=find_driver(race,code_b)
    if a is None:
        raise ValueError(f"Driver {code_a} not found in race {race['raceName']}")
    if b is None:
        raise ValueError(f"Driver {code_b} not found in race {race['raceName']}")
    for r in (a,b):
        print(r["Driver"]["familyName"],race_state(r),"|started",r["grid"],"|finished",r["position"])
    print(verdict(a,b))



def race_state(result):
    status=result["status"]
    if result["positionText"]=="W" and int(result["laps"])==0:
        return "DNS"
    if status=="Disqualified":
        return "DSQ"
    if status=="Finished" or status.startswith("+") or status=="Lapped":
        return "Finished"
    return "DNF"

def verdict(a,b):
    name_a=a["Driver"]["familyName"]
    name_b=b["Driver"]["familyName"]
    if race_state(a)=="Finished" and race_state(b)=="Finished":
        if int(a["position"])<int(b["position"]):
            return f"{name_a} finished ahead of {name_b}"
        elif int(a["position"])>int(b["position"]):
            return f"{name_b} finished ahead of {name_a}"
    return "No possible verdict, one or both drivers did not finish the race"
    

race=get_race(2026,23)
compare_driver(race,"HAM","VER")
compare_driver(race,"BOR","VER")
print_results(race)

