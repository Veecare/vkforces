import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# --- Page Configuration and State Management ---
st.set_page_config(layout="wide", page_title="Forces & Motion Tutor", page_icon="⚛️")

# Initialize session state for navigation and quiz results
if 'page' not in st.session_state:
    st.session_state.page = 'Home'
if 'quiz_results' not in st.session_state:
    st.session_state.quiz_results = None
if 'quiz_submitted' not in st.session_state:
    st.session_state.quiz_submitted = False
if 'quiz_answers' not in st.session_state:
    st.session_state.quiz_answers = {}
if 'f_right' not in st.session_state:
    st.session_state.f_right = 10
if 'f_left' not in st.session_state:
    st.session_state.f_left = 5

# --- Helper Functions ---
def set_page(page_name):
    """Changes the current page in session state."""
    st.session_state.page = page_name
    st.session_state.quiz_results = None
    st.session_state.quiz_submitted = False
    st.session_state.quiz_answers = {}

def reset_forces_state():
    """Resets the slider values for the Force Balance Simulator."""
    st.session_state.f_right = 10
    st.session_state.f_left = 5

# --- Home Page ---
def home_page():
    """Renders the main home page with an introduction."""
    st.title("Forces & Motion: An Interactive Learning Journey 🚀")
    st.markdown("""
    Welcome to your personal physics tutor! This application is designed to help you master the key concepts of forces, motion, and Newton's Laws through interactive content, engaging simulations, and a final assessment.

    **What you'll find here:**
    - **📚 Educational Content:** A detailed review of core concepts.
    - **🧪 Interactive Simulations:** Hands-on experiments to see physics in action.
    - **❓ Assessment Features:** Practice questions and a final quiz to test your knowledge.

    This platform aligns with the **Next Generation Science Standards (NGSS) MS-PS2-2**, helping you investigate how an object's motion depends on the forces acting on it and its mass.
    """)
    st.image("https://placehold.co/800x400/292F36/E1E5E8?text=Welcome+to+Forces+and+Motion+App", use_column_width=True)

# --- Educational Content Page ---
def concept_review_page():
    """Renders the educational content section."""
    st.title("📚 Educational Content")
    st.subheader("Fundamentals of Forces")
    st.write("A **force** is a push or a pull on an object. Forces are measured in **Newtons (N)**.")
    st.markdown("---")

    st.subheader("Types of Forces")
    with st.expander("Explore Common Forces"):
        st.markdown("""
        - **Gravity ($F_g$):** The force of attraction between objects with mass. On Earth, it pulls objects toward the center.
        - **Applied Force ($F_{app}$):** A force applied to an object by a person or another object.
        - **Friction ($F_f$):** A force that opposes motion. It acts in the opposite direction of the applied force.
        - **Normal Force ($F_N$):** The support force exerted by a surface on an object. It acts perpendicular to the surface.
        """)
        
    st.markdown("---")
    st.subheader("Calculating Net Force")
    st.write("Net force is the total or overall force acting on an object. To find it, you add up all the forces.")
    st.latex(r"F_{net} = \sum F")
    st.info("Remember: Forces in opposite directions subtract from each other.")

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Net Force Calculator")
        force1 = st.number_input("Force 1 (N)", value=10.0, key="net_force_calc_f1")
        direction1 = st.radio("Direction 1", ["Right", "Left"], key="dir1")
        force2 = st.number_input("Force 2 (N)", value=5.0, key="net_force_calc_f2")
        direction2 = st.radio("Direction 2", ["Right", "Left"], key="dir2")

        if st.button("Calculate Net Force"):
            net_force = 0
            if direction1 == "Right":
                net_force += force1
            else:
                net_force -= force1
            
            if direction2 == "Right":
                net_force += force2
            else:
                net_force -= force2
            
            st.success(f"The net force is **{net_force} N**.")
            if net_force > 0:
                st.info("The object will accelerate to the Right.")
            elif net_force < 0:
                st.info("The object will accelerate to the Left.")
            else:
                st.info("The forces are balanced, and the object's motion will not change.")
    with col2:
        st.subheader("Newton's Three Laws")
        st.write("#### 1. Law of Inertia")
        st.write("An object in motion stays in motion with the same speed and in the same direction unless acted upon by an unbalanced force. An object at rest stays at rest unless acted upon by an unbalanced force.")
        st.write("#### 2. Law of Acceleration")
        st.write("The acceleration of an object is directly proportional to the net force acting on it and inversely proportional to its mass.")
        st.latex(r"F_{net} = m \cdot a")
        st.write("#### 3. Law of Action-Reaction")
        st.write("For every action, there is an equal and opposite reaction.")

# --- Simulations Page ---
def simulations_page():
    """Renders the interactive simulations section."""
    st.title("🧪 Interactive Simulations")
    
    simulation_choice = st.selectbox(
        "Choose a simulation to explore:",
        ["Force & Motion Simulator", "Force Balance Simulator", "Acceleration Visualizer"]
    )

    if simulation_choice == "Force & Motion Simulator":
        st.subheader("Control an Object's Motion")
        
        col1, col2 = st.columns(2)
        with col1:
            mass = st.slider("Mass (kg)", 1, 10, 5, key="fms_mass")
            applied_force = st.slider("Applied Force (N)", -20, 20, 0, key="fms_force")
            friction = st.slider("Friction Force (N)", 0, 10, 2, key="fms_friction")
            
            net_force = applied_force - friction * np.sign(applied_force) if applied_force != 0 else 0
            
            if net_force == 0:
                acceleration = 0
            else:
                acceleration = net_force / mass
            
            st.markdown(f"**Net Force:** {net_force:.2f} N")
            st.markdown(f"**Acceleration:** {acceleration:.2f} m/s²")
        
        with col2:
            st.subheader("Velocity over Time")
            fig, ax = plt.subplots(figsize=(6, 4))
            t = np.linspace(0, 10, 100)
            v_initial = 0
            velocity = v_initial + acceleration * t
            
            ax.plot(t, velocity)
            ax.set_title("Velocity vs. Time")
            ax.set_xlabel("Time (s)")
            ax.set_ylabel("Velocity (m/s)")
            ax.grid(True)
            st.pyplot(fig)

    elif simulation_choice == "Force Balance Simulator":
        st.subheader("Visualize Balanced and Unbalanced Forces")
        st.write("Use the sliders to add forces and see the resulting net force.")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            force_right = st.slider("Force to the Right (N)", 0, 20, 10, key="f_right")
        with col2:
            force_left = st.slider("Force to the Left (N)", 0, 20, 5, key="f_left")
        with col3:
            st.write("") # Spacer for better layout
            st.write("")
            st.button("Reset Forces", on_click=reset_forces_state)

        net_force_sim = force_right - force_left
        st.markdown(f"**Net Force:** {net_force_sim} N")

        # Force Diagram Visualization
        fig, ax = plt.subplots(figsize=(8, 3))
        ax.set_xlim(-15, 15)
        ax.set_ylim(-1, 1)
        ax.axvline(0, color='gray', linestyle='--')
        
        ax.annotate(f"{force_right} N", xy=(force_right / 2, 0.5), ha='center', fontsize=12, color='green')
        ax.arrow(0, 0, force_right, 0, head_width=0.2, head_length=0.5, fc='green', ec='green')
        
        ax.annotate(f"{force_left} N", xy=(-force_left / 2, -0.5), ha='center', fontsize=12, color='red')
        ax.arrow(0, 0, -force_left, 0, head_width=0.2, head_length=0.5, fc='red', ec='red')

        if net_force_sim > 0:
            ax.annotate(f"Net Force: {net_force_sim} N", xy=(0, 0), xytext=(8, 0.8), ha='center', fontsize=14, color='blue', arrowprops=dict(facecolor='blue', shrink=0.05))
        elif net_force_sim < 0:
            ax.annotate(f"Net Force: {net_force_sim} N", xy=(0, 0), xytext=(-8, 0.8), ha='center', fontsize=14, color='blue', arrowprops=dict(facecolor='blue', shrink=0.05))
        else:
            st.success("The forces are perfectly balanced! The object's motion won't change.")

        ax.set_yticks([])
        ax.axis('off')
        st.pyplot(fig)

    elif simulation_choice == "Acceleration Visualizer":
        st.subheader("Position and Velocity Graphs")
        st.write("Explore how changing acceleration affects an object's motion graphs.")
        
        acceleration_viz = st.slider("Acceleration (m/s²)", -5.0, 5.0, 1.0, step=0.1, key="av_acc")
        initial_velocity = st.slider("Initial Velocity (m/s)", -10.0, 10.0, 0.0, step=0.1, key="av_vel")
        
        t = np.linspace(0, 10, 100)
        velocity_viz = initial_velocity + acceleration_viz * t
        position_viz = initial_velocity * t + 0.5 * acceleration_viz * t**2
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### Position vs. Time")
            fig_pos, ax_pos = plt.subplots(figsize=(6, 4))
            ax_pos.plot(t, position_viz)
            ax_pos.set_xlabel("Time (s)")
            ax_pos.set_ylabel("Position (m)")
            ax_pos.set_title("Position-Time Graph")
            ax_pos.grid(True)
            st.pyplot(fig_pos)
            
        with col2:
            st.markdown("#### Velocity vs. Time")
            fig_vel, ax_vel = plt.subplots(figsize=(6, 4))
            ax_vel.plot(t, velocity_viz)
            ax_vel.set_xlabel("Time (s)")
            ax_vel.set_ylabel("Velocity (m/s)")
            ax_vel.set_title("Velocity-Time Graph")
            ax_vel.grid(True)
            st.pyplot(fig_vel)

# --- Assessment Page ---
def assessment_page():
    """Renders the assessment and quiz section."""
    st.title("❓ Assessment")
    st.markdown("Test your knowledge with these practice questions and a final quiz.")
    
    assessment_choice = st.selectbox(
        "Choose your assessment mode:",
        ["Practice Questions", "Final Assessment Quiz"]
    )

    if assessment_choice == "Practice Questions":
        practice_questions = {
            "Conceptual": [
                {"q": "What is inertia?", "a": "The tendency of an object to resist changes in its state of motion.", "mark_scheme": "Inertia is a property of matter that describes its resistance to changes in its state of motion. An object at rest will stay at rest, and an object in motion will stay in motion, unless an unbalanced force acts on it. This is a fundamental concept of Newton's First Law. An object with more mass has more inertia."},
                {"q": "Explain how Newton's Second Law relates force, mass, and acceleration.", "a": "The acceleration of an object is directly proportional to the net force acting on it and inversely proportional to its mass.", "mark_scheme": "Newton's Second Law is described by the equation $F_{net} = m \cdot a$. This relationship tells us two things: \n\n1. If you increase the **force** on an object, its **acceleration** will increase (they are directly proportional). For example, pushing a shopping cart harder makes it speed up faster. \n2. If you increase the **mass** of an object, its **acceleration** will decrease (they are inversely proportional). For example, it's much harder to push a car than it is to push a bicycle with the same force."},
            ],
            "Calculations": [
                {"q": "If a net force of 20 N is applied to a 5 kg object, what is its acceleration?", "a": "4 m/s²", "mark_scheme": "To solve this, we use the formula $F_{net} = m \cdot a$. We can rearrange this to solve for acceleration: $a = F_{net} / m$. \n\nGiven: \n$F_{net} = 20 N$ \n$m = 5 kg$ \n\n$a = 20 N / 5 kg = 4 m/s²$. The acceleration is 4 meters per second squared."},
                {"q": "A force of 100 N pushes on a box with 20 N of friction. What is the net force?", "a": "80 N", "mark_scheme": "Net force is the sum of all forces acting on an object. Since the applied force and the friction force are in opposite directions, you must subtract them to find the net force. \n\n$F_{net} = F_{applied} - F_{friction}$ \n$F_{net} = 100 N - 20 N = 80 N$. The net force is 80 Newtons in the direction of the applied force."},
            ],
            "Laws Application": [
                {"q": "A rocket pushes hot gas downward, and the rocket moves upward. Which law is this an example of?", "a": "Newton's Third Law", "mark_scheme": "This is a perfect example of Newton's Third Law, which states that for every action, there is an equal and opposite reaction. The rocket's 'action' is to push gas downward. The gas's 'reaction' is to push the rocket upward, causing it to move."},
                {"q": "Why is it harder to push a heavy car than a light bicycle?", "a": "The car has more mass and therefore more inertia.", "mark_scheme": "This relates to Newton's First Law (Inertia). A heavy car has much more mass than a bicycle. Because inertia is directly related to mass, the car has a greater resistance to a change in its motion, making it harder to get it moving."},
            ],
            "Diagram Interpretation": [
                {"q": "If an object's force diagram shows two equal and opposite forces, what is its acceleration?", "a": "Zero", "mark_scheme": "When forces are equal and opposite, they are balanced. This means the net force is zero. According to Newton's Second Law ($F_{net} = m \cdot a$), if the net force is zero, then the acceleration must also be zero. The object will either remain at rest or continue moving at a constant velocity."},
                {"q": "In a force diagram for a skydiver falling, what are the two main forces to consider?", "a": "Gravity and air resistance", "mark_scheme": "As a skydiver falls, two primary forces act on them. **Gravity** pulls the skydiver down toward the Earth. **Air resistance** (or drag) is a force of friction that pushes upward, opposing the motion of the skydiver."},
            ]
        }

        category = st.selectbox("Select a practice category:", list(practice_questions.keys()))
        question_data = practice_questions[category]
        
        for i, item in enumerate(question_data):
            st.markdown(f"**Question {i+1}:** {item['q']}")
            
            if category == "Conceptual" and i == 1:
                user_answer = st.text_area("Your Answer:", key=f"q_{category}_{i}")
            else:
                user_answer = st.text_input("Your Answer:", key=f"q_{category}_{i}")

            if st.button("Check Answer", key=f"btn_{category}_{i}"):
                if user_answer:
                    st.success("Your answer has been recorded!")
                    st.info(f"**Mark Scheme:**")
                    st.markdown(item['mark_scheme'])
                else:
                    st.warning("Please provide an answer before checking!")

    elif assessment_choice == "Final Assessment Quiz":
        st.subheader("Final Quiz")
        st.info("Answer all 8 questions. Your results will be displayed at the end.")

        quiz_questions = [
            {"q": "What is the force that pulls an object towards the center of the Earth?", "o": ["Friction", "Normal Force", "Gravity", "Applied Force"], "a": "Gravity", "explanation": "Gravity is the force of attraction between any two objects that have mass. On a planet like Earth, gravity is what keeps us grounded and pulls all objects down toward the center."},
            {"q": "According to Newton's Second Law, if you double the force on an object, what happens to its acceleration (assuming mass is constant)?", "o": ["It is halved", "It is quadrupled", "It is doubled", "It stays the same"], "a": "It is doubled", "explanation": "The formula for Newton's Second Law is $F = m \cdot a$. Acceleration is directly proportional to force. This means if you increase the force, the acceleration increases by the same factor."},
            {"q": "An object has a mass of 10 kg and is accelerating at 3 m/s². What is the net force acting on it?", "o": ["3.3 N", "30 N", "7 N", "10 N"], "a": "30 N", "explanation": "Using the formula $F = m \cdot a$, you multiply the mass (10 kg) by the acceleration (3 m/s²). The net force is $10 \text{ kg} \times 3 \text{ m/s}^2 = 30 \text{ N}$."},
            {"q": "If a force of 5 N to the right and a force of 5 N to the left are acting on an object, what is the net force?", "o": ["10 N to the right", "10 N to the left", "0 N", "5 N to the right"], "a": "0 N", "explanation": "Net force is the sum of all forces. Since the forces are equal in magnitude and opposite in direction, they cancel each other out. $5 \text{ N} - 5 \text{ N} = 0 \text{ N}$."},
            {"q": "What happens to a moving object if all forces on it are balanced?", "o": ["It speeds up", "It slows down", "It stops", "It continues at a constant velocity"], "a": "It continues at a constant velocity", "explanation": "Balanced forces result in zero net force. According to Newton's First Law, an object in motion will stay in motion with a constant velocity unless an unbalanced force acts upon it."},
            {"q": "The normal force always acts...", "o": ["In the same direction as gravity", "Perpendicular to the surface", "In the opposite direction of motion", "In the direction of the applied force"], "a": "Perpendicular to the surface", "explanation": "The normal force is the support force exerted by a surface on an object. It always acts at a 90-degree angle (perpendicular) to the surface. For example, a book resting on a table has a normal force pushing up on it from the table."},
            {"q": "A car hits a bug. What is true about the force the car exerts on the bug compared to the force the bug exerts on the car?", "o": ["The car exerts a larger force", "The bug exerts a larger force", "The forces are equal and opposite", "The forces are not related"], "a": "The forces are equal and opposite", "explanation": "This is a classic application of Newton's Third Law. The 'action' force of the car on the bug is equal in magnitude and opposite in direction to the 'reaction' force of the bug on the car."},
            {"q": "What does a zero acceleration mean for an object?", "o": ["It is at rest", "It is speeding up", "Its velocity is not changing", "It is slowing down"], "a": "Its velocity is not changing", "explanation": "Zero acceleration means there is no change in velocity. This can be true for an object that is at rest (velocity = 0) or for an object that is moving at a constant speed in a constant direction."},
        ]

        if not st.session_state.quiz_submitted:
            with st.form("final_quiz_form"):
                for i, q_data in enumerate(quiz_questions):
                    st.markdown(f"**Question {i+1}:** {q_data['q']}")
                    st.session_state.quiz_answers[i] = st.radio("Choose one:", q_data['o'], key=f"quiz_q_{i}")
                    st.markdown("---")
                
                submitted = st.form_submit_button("Submit Quiz")
                if submitted:
                    st.session_state.quiz_submitted = True
                    correct_count = 0
                    feedback = []
                    for i, q_data in enumerate(quiz_questions):
                        user_ans = st.session_state.quiz_answers[i]
                        is_correct = (user_ans == q_data['a'])
                        if is_correct:
                            correct_count += 1
                        
                        feedback.append({
                            "question": q_data['q'],
                            "user_answer": user_ans,
                            "correct_answer": q_data['a'],
                            "is_correct": is_correct
                        })
                    
                    st.session_state.quiz_results = {
                        "score": correct_count,
                        "total": len(quiz_questions),
                        "feedback": feedback
                    }
                    st.rerun()

        else: # Quiz has been submitted, display results
            st.subheader("Quiz Results")
            results = st.session_state.quiz_results
            score = results['score']
            total = results['total']
            
            st.metric(label="Your Score", value=f"{score}/{total}")
            
            if score == total:
                st.balloons()
                st.success("🥳 You got a perfect score! Excellent work!")
            elif score >= total * 0.7:
                st.info("👏 Great job! You have a strong understanding of the concepts.")
            else:
                st.warning("Keep practicing! Review the concepts and try again.")
            
            with st.expander("Show Detailed Feedback"):
                for i, result in enumerate(results['feedback']):
                    status_icon = "✅" if result['is_correct'] else "❌"
                    st.markdown(f"**{i+1}. {result['question']}** {status_icon}")
                    st.markdown(f"Your Answer: **{result['user_answer']}**")
                    if not result['is_correct']:
                        st.markdown(f"Correct Answer: **{result['correct_answer']}**")
                    
                    # Display the detailed explanation (mark scheme)
                    st.markdown(f"**Explanation:** {quiz_questions[i]['explanation']}")
                    st.markdown("---")
            
            if st.button("Take Quiz Again"):
                st.session_state.quiz_submitted = False
                st.session_state.quiz_answers = {}
                st.rerun()

# --- Main App Logic ---
def main():
    """Controls the page navigation based on session state."""
    with st.sidebar:
        st.title("Navigation")
        if st.button("Home", use_container_width=True):
            set_page("Home")
        if st.button("📚 Content", use_container_width=True):
            set_page("Content")
        if st.button("🧪 Simulations", use_container_width=True):
            set_page("Simulations")
        if st.button("❓ Assessment", use_container_width=True):
            set_page("Assessment")

    if st.session_state.page == 'Home':
        home_page()
    elif st.session_state.page == 'Content':
        concept_review_page()
    elif st.session_state.page == 'Simulations':
        simulations_page()
    elif st.session_state.page == 'Assessment':
        assessment_page()

if __name__ == "__main__":
    main()