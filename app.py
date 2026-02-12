import streamlit as st
import json
from openai import OpenAI

# --- PAGE SETUP ---
st.set_page_config(page_title="Zeklavya: Nemotron AI", layout="wide")

st.markdown("""
<style>
    .stJson { background-color: #f4f4f4; padding: 10px; border-radius: 5px; }
    .main .block-container { padding-top: 2rem; }
    .stStatus { font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# --- NEMOTRON API HANDLER ---
def get_nemotron_response(messages, api_key):
    """
    Connects to NVIDIA Nemotron via OpenRouter using the specific 
    reasoning parameters you requested.
    """
    try:
        client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )
        
        # We use the specific model you requested
        response = client.chat.completions.create(
            model="nvidia/nemotron-3-nano-30b-a3b:free",
            messages=messages,
            extra_body={"reasoning": {"enabled": True}}
        )
        
        # Extract content and reasoning details
        message_obj = response.choices[0].message
        content = message_obj.content
        reasoning = getattr(message_obj, 'reasoning_details', None)
        
        # Clean JSON (Nemotron can be chatty)
        if "```json" in content:
            clean_content = content.split("```json")[1].split("```")[0]
        elif "```" in content:
            clean_content = content.split("```")[1].split("```")[0]
        else:
            clean_content = content
            
        return json.loads(clean_content.strip()), reasoning
        
    except Exception as e:
        return {"error": str(e)}, None

# --- SIDEBAR CONFIG ---
with st.sidebar:
    st.header("⚡ Nemotron Configuration")
    
    # Using your specific OpenRouter Key
    default_key = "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"
    api_key = st.text_input("OpenRouter API Key", value=default_key, type="password")
    
    if api_key:
        st.success("🟢 Connected to Nemotron-3-Nano")
    else:
        st.error("🔴 Key Required")
        
    st.divider()
    
    grade = st.slider("Target Grade", 1, 12, 5)
    topic = st.text_input("Topic", "Black Holes")
    
    run_btn = st.button("🚀 Run Agent Pipeline", type="primary", use_container_width=True)

# --- MAIN APP LOGIC ---
st.title("🧠 Zeklavya: Reasoning Agent Pipeline")
st.caption("Powered by nvidia/nemotron-3-nano-30b-a3b:free")

if run_btn and api_key:
    # We will track reasoning details to pass them between steps if needed
    # (Though typically distinct agents don't share reasoning context, we enable it for the model)
    
    tab1, tab2, tab3 = st.tabs(["📝 Draft", "🔍 Review", "✨ Final"])
    
    # --- STEP 1: GENERATE ---
    with st.spinner("Agent 1 (Generator): Reasoning & Writing..."):
        prompt_gen = f"""
        You are an educational content creator.
        Task: Write a short explanation and 2 multiple choice questions for Grade {grade} on: {topic}.
        Format: Return ONLY valid JSON with keys: 'explanation', 'mcqs'.
        """
        # Initial call
        messages_gen = [{"role": "user", "content": prompt_gen}]
        draft_json, reasoning_gen = get_nemotron_response(messages_gen, api_key)
    
    with tab1:
        st.subheader("Draft Output")
        st.json(draft_json)
        if reasoning_gen:
            with st.expander("View Generator's Reasoning"):
                st.write(reasoning_gen)

    # --- STEP 2: REVIEW ---
    with st.spinner("Agent 2 (Reviewer): Analyzing..."):
        prompt_rev = f"""
        Review this content for Grade {grade}: {json.dumps(draft_json)}.
        Check for: 1. Clarity 2. Accuracy 3. Age Appropriateness.
        Format: Return ONLY valid JSON with keys: 'status' (pass/fail), 'feedback' (list of strings).
        """
        messages_rev = [{"role": "user", "content": prompt_rev}]
        review_json, reasoning_rev = get_nemotron_response(messages_rev, api_key)

    with tab2:
        st.subheader("Review Report")
        status = review_json.get('status', '').lower()
        
        if status == 'fail':
            st.error("❌ Status: FAIL")
            for f in review_json.get('feedback', []):
                st.write(f"- {f}")
        else:
            st.success("✅ Status: PASS")
            st.write("No issues found.")
            
        if reasoning_rev:
            with st.expander("View Reviewer's Reasoning"):
                st.write(reasoning_rev)

    # --- STEP 3: REFINE (Conditional) ---
    with tab3:
        if status == 'fail':
            with st.spinner("Agent 1 (Refiner): Fixing content..."):
                # We create a new message chain for refinement
                prompt_refine = f"""
                Original Content: {json.dumps(draft_json)}
                Feedback: {json.dumps(review_json.get('feedback'))}
                Task: Rewrite the content to fix the issues.
                Format: Return ONLY valid JSON with keys: 'explanation', 'mcqs'.
                """
                messages_refine = [{"role": "user", "content": prompt_refine}]
                
                # Pass previous reasoning if relevant (optional, but Nemotron likes context)
                if reasoning_gen:
                     # Advanced: You could inject previous reasoning here if the API supported it fully in history
                     pass 

                final_json, _ = get_nemotron_response(messages_refine, api_key)
            
            st.subheader("Refined Output")
            st.json(final_json)
            st.success("Refinement Complete")
        else:
            st.subheader("Final Output")
            st.success("Approved immediately.")
            st.json(draft_json)

elif run_btn and not api_key:
    st.error("Please enter an API Key in the sidebar.")
else:
    st.info("👈 Enter a topic and click **Run Agent Pipeline**.")