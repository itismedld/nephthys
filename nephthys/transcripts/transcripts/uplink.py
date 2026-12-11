from nephthys.transcripts.transcript import Transcript


class Uplink(Transcript):
    """Transcript for Uplink"""

    program_name: str = "Uplink"
    program_owner: str = "U07E6TW9DL0"

    help_channel: str = "C0CF4U1931R"  # #uplink-help
    ticket_channel: str = "C0CRWGREC2G"  # #uplink-tickets
    team_channel: str = "C0CRWGREC2G"  # also #uplink-tickets

    faq_link: str = "https://uplink.hackclub.com/faq"  # Shredder FAQ

    first_ticket_create: str = f"""
Hey there (user), welcome to Uplink's help channel! Someone will come along soon to answer your question. While you're waiting, check the <{faq_link}|FAQ> to see if it's alread been answered.
If your question's been answered, click below to mark it as resolved!
"""
    ticket_create: str = f"Someone will come along soon! In the meantime, check if your question's already been answered in the <{faq_link}|FAQ>. If it has been, click the button below to mark it resolved!"
    resolve_ticket_button: str = "solved!"
    ticket_resolve: str = f"<@{{user_id}}> marked this as resolved! If you need any more support, make a new post in <#{help_channel}>!"

    not_allowed_channel: str = f"whoops, looks like you're not supposed to be in that channel, talk to <@{program_owner}> if that's wrong"
