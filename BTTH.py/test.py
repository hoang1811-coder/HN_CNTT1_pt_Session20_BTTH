import unittest
from main import calculate_total_revenue


class TestRevenue(unittest.TestCase):

    def test_revenue_with_booked_and_cancelled(self):

        tickets = [
            {
                "ticket_id": "T01",
                "price": 500.0,
                "status": "Booked"
            },
            {
                "ticket_id": "T02",
                "price": 300.0,
                "status": "Cancelled"
            },
            {
                "ticket_id": "T03",
                "price": 500.0,
                "status": "Booked"
            }
        ]

        self.assertEqual(
            calculate_total_revenue(tickets),
            1000.0
        )

    def test_revenue_empty_list(self):

        tickets = []

        self.assertEqual(
            calculate_total_revenue(tickets),
            0.0
        )


if __name__ == "__main__":
    unittest.main()