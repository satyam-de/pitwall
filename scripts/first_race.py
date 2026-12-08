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
    for code in (code_a,code_b):
        r=find_driver(race,code)
        print(r["Driver"]["familyName"],"started",r["grid"],"finished",r["position"])



def race_state(result):
    status=result["status"]
    if result["positionText"]=="W" and int(result["laps"])==0:
        return "DNS"
    if status=="Disqualified":
        return "DSQ"
    if status=="Finished" or status.startswith("+") or status=="Lapped":
        return "Finished"
    return "DNF"
    

race=get_race(2023,18)
print(race["raceName"])
for code in ("HAM","LEC","VER"):
    r=find_driver(race,code)
    print(code,race_state(r),r["positionText"],r["status"])


print_results(race)

