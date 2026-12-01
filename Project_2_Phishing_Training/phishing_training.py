import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Phishing Awareness Training", page_icon="🎣", layout="wide")

# --- DATA STRUCTURE FOR SCENARIOS ---
SCENARIOS = [
    {
        "id": 1,
        "title": "Scenario 1: The Urgent IT Notice",
        "email": """
**From:** IT.Support@company-secure-login.com  
**To:** employee@yourcompany.com  
**Subject:** URGENT: Your password expires in 2 hours!

Dear User,  
Our system indicates that your network password will expire today. To avoid losing access to your email and files, you must click the link below immediately to update your credentials.

[ >>> Click Here to Keep Your Current Password <<< ]

Thank you,  
IT Helpdesk
        """,
        "is_phishing": True,
        "explanation": """
**Red Flags:**
* **Urgency:** It threatens that you will lose access in 2 hours to make you panic and act without thinking.
* **Sender Address:** The domain `@company-secure-login.com` is NOT your company's real domain. Attackers buy fake domains that look similar (Typosquatting).
* **The Link:** The link text says "Click Here" instead of showing the actual URL.
        """
    },
    {
        "id": 2,
        "title": "Scenario 2: The Fake Invoice",
        "email": """
**From:** billing@microsoft-support.com  
**To:** finance@yourcompany.com  
**Subject:** Invoice #8892 Overdue

Hello,  
Please find attached the invoice for your Office 365 subscription. The payment is currently overdue. Please open the attached PDF file to review the charges and process payment immediately.

**Attachment:** Invoice_8892.pdf.exe

Regards,  
Billing Team
        """,
        "is_phishing": True,
        "explanation": """
**Red Flags:**
* **Double Extension:** Look at the attachment: `Invoice_8892.pdf.exe`. The `.exe` means it is an executable program (malware), not a PDF document.
* **Unexpected Attachment:** You should never open unexpected attachments from external senders.
* **Sender Address:** Microsoft will not send billing emails from a generic `.com` address. 
        """
    },
    {
        "id": 3,
        "title": "Scenario 3: The HR Update",
        "email": """
**From:** hr@yourcompany.com  
**To:** all-staff@yourcompany.com  
**Subject:** Updated Holiday Schedule for 2024

Dear Team,  
Please review the attached PDF for the updated holiday schedule. There is no action required at this time. Enjoy your weekend!

Best,  
Human Resources
        """,
        "is_phishing": False,
        "explanation": """
**Why it's safe:**
* **Correct Sender:** The email comes from `@yourcompany.com`, the legitimate internal domain.
* **No Urgency:** It says "no action required" and doesn't threaten the user.
* **Standard Attachment:** A PDF for a holiday schedule is a standard, safe corporate document.
        """
    }
]

# --- INITIALIZE SESSION STATE FOR SCORING ---
if 'score' not in st.session_state:
    st.session_state.score = 0

# --- HELPER FUNCTIONS ---
def reset_quiz():
    """Resets the score and answered questions."""
    st.session_state.score = 0
    # Delete the specific answer keys to clear the radio buttons
    for i in range(1, 4):
        if f"ans{i}" in st.session_state:
            del st.session_state[f"ans{i}"]

# --- UI RENDER FUNCTIONS ---
def render_header():
    st.title("🎣 Phishing Awareness Training")
    st.markdown("""
    Welcome to the interactive training module! Phishing is a type of **social engineering** attack where attackers deceive people into revealing sensitive information or installing malware. 
    **Test your skills below to spot the fakes!**
    """)
    st.divider()

def render_scenario(scenario):
    st.subheader(scenario["title"])
    
    with st.container(border=True):
        st.markdown(scenario["email"])
    
    choice = st.radio(
        "What do you think this email is?", 
        ("Select an answer...", "Safe Email", "Phishing Attempt"), 
        key=f"q{scenario['id']}"
    )
    
    if choice != "Select an answer...":
        is_correct = (choice == "Phishing Attempt" and scenario["is_phishing"]) or \
                     (choice == "Safe Email" and not scenario["is_phishing"])
        
        # Update score only the first time they answer
        if f"ans{scenario['id']}" not in st.session_state:
            st.session_state[f"ans{scenario['id']}"] = True
            if is_correct:
                st.session_state.score += 1

        if is_correct:
            st.success("✅ **Correct!**")
        else:
            st.error("❌ **Incorrect.** You missed some key indicators.")
        
        st.info(scenario["explanation"])
    
    st.divider()

def render_best_practices():
    st.subheader("🛡️ Best Practices to Avoid Falling Victim")
    st.markdown("""
    1. **Verify the Sender:** Always hover over the sender's name to see the actual email address.
    2. **Think Before You Click:** Hover over links to see where they actually go before clicking.
    3. **Look for Urgency:** Be suspicious of emails demanding immediate action.
    4. **Check for Grammar/Spelling:** Many phishing emails have poor grammar or spelling errors.
    5. **Use MFA:** Multi-Factor Authentication is your best defense, even if they steal your password.
    """)

# --- MAIN APP LOGIC ---
def main():
    render_header()
    
    with st.sidebar:
        st.header("📊 Your Progress")
        st.metric(label="Current Score", value=f"{st.session_state.score} / {len(SCENARIOS)}")
        
        if st.button("Reset Quiz"):
            reset_quiz()
            st.rerun()

    for scenario in SCENARIOS:
        render_scenario(scenario)
        
    render_best_practices()

if __name__ == "__main__":
    main()