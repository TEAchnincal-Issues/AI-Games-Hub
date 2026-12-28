

LINE = "=" * 40


def show_top_players(players):
    top_five = sorted(players , key=lambda p: p["score"]["wins"] , reverse=True)[:5]


    print(f"""
Standing
{LINE}
""")
    
    for i, player in enumerate(top_five, 1):
        print(f'{i}. {player["name"]} : {player["score"]["wins"]} Wins')

    input("Press Enter to continue...")