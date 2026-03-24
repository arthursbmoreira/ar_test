import unittest

from Payment import PaymentException, UsernameException
from User import User


class MiniVenmo:
    def create_user(self, username, balance, credit_card_number):
        user = User(username)
        user.add_credit_card(credit_card_number)
        user.add_to_balance(balance)
        return user

    def render_feed(self, feed):
        for f in feed:
            print(f)

    @classmethod
    def run(cls):
        venmo = cls()

        try:
            bobby = venmo.create_user("Bobby", 5.00, "4111111111111111")
            carol = venmo.create_user("Carol", 10.00, "4242424242424242")

            # should complete using balance
            bobby.pay(carol, 5.00, "Coffee")

            # should complete using card
            carol.pay(bobby, 15.00, "Lunch")
        except UsernameException as e:
            print(e)
        except PaymentException as e:
            print(e)

        feed = bobby.retrieve_feed()
        # venmo.render_feed(feed)

        # bobby.add_friend(carol)


class TestUser(unittest.TestCase):

    def test_this_works(self):
        with self.assertRaises(UsernameException):
            raise UsernameException()


if __name__ == "__main__":
    MiniVenmo.run()
    # unittest.main()
