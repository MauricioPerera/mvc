"""Print the main and retrospective scores side by side."""
from field import ARMS, MODELS, replay
from sensitivity import sensitivity


def show(data):
    for m in MODELS:
        for arm in ARMS:
            print(m, arm, data["models"][m][arm]["totals"])
    print(data["differences"], data["mean_difference"], data["p_two_sided"])


if __name__ == "__main__":
    show(replay())
    rescored = sensitivity()
    print("Agreement:", rescored["agreement"], "/192")
    show(rescored["rescored"])
