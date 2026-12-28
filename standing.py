
def show_top_players(players):
    top_five = sorted(players , key=lambda p: p["score"]["wins"] , reverse=True)[:5]

    for i, player in enumerate(top_five, 1):
        print(f'{i}. {player["name"]} : {player["score"]["wins"]} Wins')
