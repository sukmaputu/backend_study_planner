from datetime import date, timedelta


def update_review(card, quality):

    if quality < 3:
        card.repetition = 0
        card.interval = 1

    else:

        card.repetition += 1

        if card.repetition == 1:
            card.interval = 1

        elif card.repetition == 2:
            card.interval = 6

        else:
            card.interval *= card.ease_factor

        card.ease_factor += (
            0.1
            - (5 - quality)
            * (
                0.08
                + (5 - quality)
                * 0.02
            )
        )

    card.next_review = (
        date.today()
        + timedelta(
            days=int(card.interval)
        )
    )

    card.save()