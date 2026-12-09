import os

TEXT = """Today: pick dentists in one city. Agent lists 200 with 4+ stars, unanswered reviews, no online booking; builds one demo: booking page + FAQ chat trained on their services/prices + 10 review replies.
Offer: "Live in 48h for $279, refund if late." No monthly fee; one new patient covers it. They pay by payment link to book. Start cost: $0, free tiers and your phone.
Days 1-4: send 60 personalised emails/DMs a day with their name, a real unanswered review, and the demo link; call or walk in to the 20 nearest.
Days 3-7: agent drafts follow-ups and objections, builds each sold site from the template in 48h; I do 15-min calls, check facts, deliver, ask referrals.
Math: 240 touches -> ~24 replies -> 12 calls (expect no-shows) -> 4 sales x $279 = $1,116. Stripe fees ~$34, net ~$1,082. Most ignore you; 4 yeses is the whole job."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
