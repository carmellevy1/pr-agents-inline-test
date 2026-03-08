from datetime import datetime, timedelta


class SubscriptionManager:
    def __init__(self, db_client):
        self.db = db_client

    def create_subscription(self, user_id, plan_id, billing_cycle):
        subscription = {
            "user_id": user_id,
            "plan_id": plan_id,
            "billing_cycle": billing_cycle,
            "created_at": datetime.utcnow().isoformat(),
            "status": "active",
        }
        self.db.insert("subscriptions", subscription)
        return subscription

    def cancel_subscription(self, subscription_id):
        sub = self.db.find("subscriptions", subscription_id)
        if not sub:
            raise ValueError(f"Subscription {subscription_id} not found")
        sub["status"] = "cancelled"
        sub["cancelled_at"] = datetime.utcnow().isoformat()
        self.db.update("subscriptions", subscription_id, sub)
        return sub

    def renew_subscription(self, subscription_id):
        sub = self.db.find("subscriptions", subscription_id)
        if not sub:
            raise ValueError(f"Subscription {subscription_id} not found")
        if sub["status"] != "active":
            raise ValueError("Cannot renew non-active subscription")
        cycle = sub.get("billing_cycle", "monthly")
        if cycle == "monthly":
            delta = timedelta(days=30)
        elif cycle == "yearly":
            delta = timedelta(days=365)
        else:
            delta = timedelta(days=30)
        sub["next_renewal"] = (datetime.utcnow() + delta).isoformat()
        self.db.update("subscriptions", subscription_id, sub)
        return sub
