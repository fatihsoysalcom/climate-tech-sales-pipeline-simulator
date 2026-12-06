import random

class ClimateTechDeal:
    def __init__(self, client_name, emission_tons, regulatory_urgency):
        self.client_name = client_name
        self.emission_tons = emission_tons
        self.regulatory_urgency = regulatory_urgency  # 1 to 5 scale
        self.stage = "Lead"
        self.deal_value = emission_tons * 45  # Estimated value based on carbon offset impact

    def advance_stage(self):
        stages = ["Lead", "Technical Audit", "Regulatory Compliance Review", "Proposal", "Closed-Won"]
        current_index = stages.index(self.stage)
        if current_index < len(stages) - 1:
            self.stage = stages[current_index + 1]

class RepeatableSalesPipeline:
    def __init__(self):
        self.deals = []

    def add_deal(self, deal):
        self.deals.append(deal)

    def simulate_quarter(self):
        print("--- Starting Q-2026 Climate Tech Sales Cycle Simulation ---\n")
        for month in range(1, 4):
            print(f"=== Month {month} ===")
            for deal in self.deals:
                if deal.stage == "Closed-Won":
                    continue
                
                # Repeatable sales logic: higher regulatory urgency accelerates the deal
                progress_chance = 0.4 + (deal.regulatory_urgency * 0.1)
                if random.random() < progress_chance:
                    deal.advance_stage()
                    print(f"[Advancement] {deal.client_name} moved to '{deal.stage}' (Value: ${deal.deal_value:,.2f})")
                else:
                    print(f"[Stalled] {deal.client_name} remains in '{deal.stage}'")
            print("")

    def generate_report(self):
        print("=== Q-2026 Repeatable Sales Report ===")
        total_pipeline_value = sum(d.deal_value for d in self.deals if d.stage != "Closed-Won")
        closed_revenue = sum(d.deal_value for d in self.deals if d.stage == "Closed-Won")
        
        print(f"Total Active Pipeline Value: ${total_pipeline_value:,.2f}")
        print(f"Total Closed-Won Revenue:   ${closed_revenue:,.2f}\n")
        
        print("Detailed Deal Status:")
        for deal in self.deals:
            print(f"- {deal.client_name}: {deal.stage} (${deal.deal_value:,.2f}, Urgency: {deal.regulatory_urgency}/5)")

if __name__ == "__main__":
    random.seed(42)  # For reproducible simulation
    pipeline = RepeatableSalesPipeline()
    
    # Simulating complex B2B climate tech prospects requiring regulatory compliance focus
    pipeline.add_deal(ClimateTechDeal("Global Steel Corp", 120000, 5))
    pipeline.add_deal(ClimateTechDeal("Nordic Logistics", 45000, 3))
    pipeline.add_deal(ClimateTechDeal("Aegean Cement", 85000, 4))
    
    pipeline.simulate_quarter()
    pipeline.generate_report()
