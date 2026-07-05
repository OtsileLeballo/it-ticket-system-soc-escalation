# ============================================================
# IT TICKET SYSTEM + SOC ESCALATION
# IT Support + Security Hybrid Project
# ============================================================

import datetime

# ============================================================
# PART 1: TICKET CLASS
# ============================================================

class Ticket:
    """A single IT support ticket"""
    
    def __init__(self, ticket_id, reporter, issue, category):
        self.id = ticket_id
        self.reporter = reporter
        self.issue = issue
        self.category = category
        self.status = "Open"
        self.created = datetime.datetime.now()
        self.resolved = None
        self.soc_escalated = False
        self.soc_reason = None
    
    def escalate_to_soc(self, reason):
        """Escalate this ticket to SOC"""
        self.soc_escalated = True
        self.status = "Escalated to SOC"
        self.soc_reason = reason
    
    def resolve(self):
        """Resolve the ticket"""
        self.status = "Resolved"
        self.resolved = datetime.datetime.now()
    
    def get_summary(self):
        """Get a summary of the ticket"""
        icon = "🔴" if self.soc_escalated else "🟢"
        return f"{icon} {self.id}: {self.issue} ({self.status})"
    
    def get_details(self):
        """Get full ticket details"""
        print(f"\n📋 TICKET: {self.id}")
        print("-" * 40)
        print(f"   Issue: {self.issue}")
        print(f"   Category: {self.category}")
        print(f"   Reporter: {self.reporter}")
        print(f"   Status: {self.status}")
        print(f"   Created: {self.created.strftime('%Y-%m-%d %H:%M')}")
        if self.resolved:
            print(f"   Resolved: {self.resolved.strftime('%Y-%m-%d %H:%M')}")
        if self.soc_escalated:
            print(f"   🚨 SOC Escalated: Yes")
            print(f"   SOC Reason: {self.soc_reason}")

# ============================================================
# PART 2: TICKET SYSTEM CLASS
# ============================================================

class TicketSystem:
    """Manages all tickets and handles SOC escalation"""
    
    def __init__(self):
        self.tickets = []
        self.security_keywords = [
            "phishing", "strange email", "account locked", "password reset",
            "unusual activity", "hacked", "breach", "virus", "malware",
            "ransomware", "suspicious", "unauthorized", "login attempt",
            "fraud", "scam", "compromised"
        ]
        self.ticket_counter = 0
    
    def create_ticket(self, reporter, issue, category="General"):
        """Create a new ticket"""
        self.ticket_counter += 1
        ticket_id = f"INC-{self.ticket_counter:04d}"
        ticket = Ticket(ticket_id, reporter, issue, category)
        self.tickets.append(ticket)
        print(f"\n✅ Ticket created: {ticket_id}")
        print(f"   Issue: {issue}")
        print(f"   Reporter: {reporter}")
        
        # Check if this ticket needs SOC escalation
        self._check_for_escalation(ticket)
        
        return ticket
    
    def _check_for_escalation(self, ticket):
        """Check if ticket should be escalated to SOC based on keywords"""
        issue_lower = ticket.issue.lower()
        for keyword in self.security_keywords:
            if keyword in issue_lower:
                ticket.escalate_to_soc(f"Security keyword detected: '{keyword}'")
                print(f"   🚨 ESCALATED to SOC: {keyword}")
                return True
        print("   ℹ️ No security keywords detected - ticket remains in IT support")
        return False
    
    def list_all_tickets(self):
        """Show all tickets in the system"""
        print("\n" + "=" * 50)
        print("📋 TICKET SUMMARY")
        print("=" * 50)
        
        if not self.tickets:
            print("   No tickets in the system")
            return
        
        open_tickets = sum(1 for t in self.tickets if t.status == "Open")
        escalated = sum(1 for t in self.tickets if t.soc_escalated)
        resolved = sum(1 for t in self.tickets if t.status == "Resolved")
        
        print(f"\n📊 Statistics:")
        print(f"   Total tickets: {len(self.tickets)}")
        print(f"   Open: {open_tickets}")
        print(f"   Escalated to SOC: {escalated}")
        print(f"   Resolved: {resolved}")
        
        print("\n📝 Ticket List:")
        for ticket in self.tickets:
            print(f"   {ticket.get_summary()}")
    
    def show_soc_escalations(self):
        """Show only tickets escalated to SOC"""
        print("\n" + "=" * 50)
        print("🚨 SOC ESCALATIONS")
        print("=" * 50)
        
        soc_tickets = [t for t in self.tickets if t.soc_escalated]
        
        if not soc_tickets:
            print("   ✅ No tickets escalated to SOC")
            return
        
        print(f"\n   {len(soc_tickets)} ticket(s) escalated to SOC:")
        for ticket in soc_tickets:
            print(f"\n   📌 {ticket.id}: {ticket.issue}")
            print(f"      Reporter: {ticket.reporter}")
            print(f"      Reason: {ticket.soc_reason}")
            print(f"      Action: 🚨 Investigate immediately")
    
    def resolve_ticket(self, ticket_id):
        """Resolve a ticket by its ID"""
        for ticket in self.tickets:
            if ticket.id == ticket_id:
                if ticket.soc_escalated:
                    print(f"\n⚠️ WARNING: {ticket_id} was escalated to SOC")
                    print("   Ensure SOC team has completed their investigation")
                ticket.resolve()
                print(f"\n✅ {ticket_id} resolved")
                return
        print(f"\n❌ Ticket {ticket_id} not found")
    
    def generate_report(self):
        """Generate a professional IT/SOC report"""
        print("\n" + "=" * 60)
        print("        📋 IT SUPPORT + SOC INCIDENT REPORT")
        print("=" * 60)
        print(f"Generated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M')}")
        
        total = len(self.tickets)
        escalated = sum(1 for t in self.tickets if t.soc_escalated)
        resolved = sum(1 for t in self.tickets if t.status == "Resolved")
        open_tickets = sum(1 for t in self.tickets if t.status == "Open")
        
        print("\n📊 OVERVIEW")
        print("-" * 40)
        print(f"   Total tickets: {total}")
        print(f"   🟢 Resolved: {resolved}")
        print(f"   🟡 Open: {open_tickets}")
        print(f"   🔴 Escalated to SOC: {escalated}")
        
        if escalated > 0:
            print("\n🚨 ESCALATED TICKETS")
            print("-" * 40)
            for ticket in self.tickets:
                if ticket.soc_escalated:
                    print(f"\n   {ticket.id}: {ticket.issue}")
                    print(f"      Reporter: {ticket.reporter}")
                    print(f"      Category: {ticket.category}")
                    print(f"      Reason: {ticket.soc_reason}")
                    print(f"      ⚠️ Action: SOC investigation required")
        
        print("\n📌 RECOMMENDATIONS")
        print("-" * 40)
        print("   1. 🔴 Priority 1: Investigate all SOC escalated tickets")
        print("   2. 🔐 Reset passwords for affected users where applicable")
        print("   3. 📍 Review and update security policies if needed")
        print("   4. 📝 Document findings and update knowledge base")
        print("   5. 📊 Report critical incidents to management")
        
        print("\n" + "=" * 60)
        print("End of Report")
        print("=" * 60)

# ============================================================
# PART 3: DEMONSTRATION
# ============================================================

def run_demo():
    """Run a complete demo of the ticket system"""
    
    print("\n🚀 IT TICKET SYSTEM + SOC ESCALATION")
    print("=" * 50)
    print("This system manages IT support tickets and automatically")
    print("escalates security-related incidents to SOC.")
    
    system = TicketSystem()
    
    print("\n📝 CREATING TICKETS...")
    print("-" * 40)
    
    ticket1 = system.create_ticket(
        "jsmith@company.com",
        "My computer is running slow",
        "Performance"
    )
    
    ticket2 = system.create_ticket(
        "bwilliams@company.com",
        "I received a strange email asking me to reset my password",
        "Phishing"
    )
    
    ticket3 = system.create_ticket(
        "cwilson@company.com",
        "I can't connect to the VPN",
        "Network"
    )
    
    ticket4 = system.create_ticket(
        "athompson@company.com",
        "My account keeps getting locked out - I think someone is trying to hack me",
        "Access"
    )
    
    ticket5 = system.create_ticket(
        "davis@company.com",
        "Printer in room 302 is not working",
        "Hardware"
    )
    
    ticket6 = system.create_ticket(
        "mrobinson@company.com",
        "Received a suspicious attachment from an unknown sender",
        "Security"
    )
    
    system.list_all_tickets()
    system.show_soc_escalations()
    
    print("\n🔧 RESOLVING TICKETS...")
    print("-" * 40)
    system.resolve_ticket("INC-0001")
    system.resolve_ticket("INC-0003")
    
    system.show_soc_escalations()
    system.generate_report()

# ============================================================
# RUN THE DEMO
# ============================================================

if __name__ == "__main__":
    run_demo()
