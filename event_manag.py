import streamlit as st
from database import *
from datetime import datetime
import pickle
from PIL import Image

if "user" not in st.session_state:
    st.session_state.user = None

if "redirect_action" not in st.session_state:
    st.session_state.redirect_action = None

if "main_admin" not in st.session_state:
    st.session_state.main_admin = None

menu=st.sidebar.selectbox("Menu",['Home','Register','Login','Event','Admin'])
if st.session_state.user:
    st.sidebar.success(f"Logged in as: {st.session_state.user['role']}")

    if st.sidebar.button("Logout"):
        for key in ["user", "event_action", "redirect_action"]:
            if key in st.session_state:
                del st.session_state[key]

        st.success("Logged out successfully")
        st.rerun()
#**************************Home page*******************************
if menu=="Home":
    st.title("🎤 TECHY TALKIES")
    img=Image.open('Techy_talkies.jpg')
    st.image(img,width=900)
    st.markdown("""
    ## 🚀 Techy Talkies 

    ### Connecting Innovators. Inspiring Technology.

    > A vibrant space where technology enthusiasts collaborate, innovate, and grow together.

    #### 🌟 What We Offer:
    - 🔍 Insightful discussions on emerging technologies  
    - 🎓 Engaging one-day workshops  
    - 💡 A creative hub for breakthrough ideas  
    - 🎮 Interactive tech games for young innovators  

    ---
    ✨ *Empowering minds. Building the future.*
    """)
   
   #************Register page*****************#
elif menu == "Register":

    st.subheader("Create Account")

    name = st.text_input("Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Register"):

        # If redirected from Add Event → Make admin
        if st.session_state.redirect_action == "make_admin":
            create_user(name, email, password, role="admin")
            st.success("Admin Account Created Successfully!")
            st.session_state.redirect_action = None
        else:
            create_user(name, email, password)
            st.success("User Account Created Successfully!")

#*********************Login Page******************************************
elif menu == "Login":

    st.subheader("Login")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = authenticate_user(email, password)

        if user:
            st.session_state.user = {
                "user_id": user[0],
                "role": user[1]
            }
            st.success("Login Successful")
            st.rerun()
        else:
            st.error("Invalid Email or Password")

#***************************event*******************************
elif menu=="Event":
    st.subheader("Hey! Different events are waiting for us 🎉")
    st.subheader("Choose what you want to do")

        # Initialize event_action
    if "event_action" not in st.session_state:
            st.session_state.event_action = None

    col1, col2 = st.columns(2)

    #     # ---------------- REGISTER EVENT ----------------
    with col1:
        if st.button("🎟 Register for Event"):
            st.session_state.event_action = "Register for Event"

    #     # ---------------- ADD EVENT ----------------
    with col2:
        if st.button("➕ Add Event"):
            st.session_state.event_action = "Add Event"

 # ================= REGISTER EVENT =================

    if st.session_state.event_action == "Register for Event":

            # If not logged in → show login form here
            if st.session_state.user is None:

                st.warning("Please Login to Register for Events")

                email = st.text_input("Email")
                password = st.text_input("Password", type="password")

                if st.button("Login"):
                    user = authenticate_user(email, password)
                    if user:
                        st.session_state.user = {
                            "user_id": user[0],
                            "role": user[1]
                        }
                        st.success("Login Successful")
                        st.rerun()
                    else:
                        st.error("Invalid Credentials")

            else:
                # Show approved events
                events = fetch_event()

                if events:
                    for event in events:
                        st.write(f"### {event['title']}")
                        st.write(event['description'])
                        st.write(f"📅 {event['event_date']}")

                        if st.button(f"Register {event['title']}", key=event['event_id']):
                            register_event(
                                st.session_state.user["user_id"],
                                event["event_id"]
                            )
                            st.success("Registered Successfully!")
                else:
                    st.info("No Approved Events Available")

#************************Add event********************

    if st.session_state.event_action == "Add Event":

        # NOT LOGGED IN → Show Admin Registration
        if st.session_state.user is None:

            st.warning("You must register as Admin to Add Events")

            st.subheader("Admin Registration")

            name = st.text_input("Name", key="admin_name")
            email = st.text_input("Email", key="admin_email")
            password = st.text_input("Password", type="password", key="admin_password")

            if st.button("Register as Admin"):

                create_user(name, email, password, role="admin")

                user = authenticate_user(email, password)

                # If using tuple return
                st.session_state.user = {
                    "user_id": user[0],
                    "role": user[1]
                }

                st.success("Admin Account Created & Logged In Successfully")
                st.rerun()

        # LOGGED IN → CHECK ROLE
        else:

            if st.session_state.user.get("role") != "admin":
                st.error("Only Admin can Add Events")
                st.stop()

            # ADMIN SECTION
            st.subheader("Add New Event")

            title = st.text_input("Title")
            description = st.text_area("Description")
            event_date = st.date_input("Event Date")
            reg_start = st.date_input("Registration Start")
            reg_stop = st.date_input("Registration End")
            location = st.text_input("Location")
            max_participants = st.number_input("Max Participants", min_value=1)

            if st.button("Submit Event"):
                create_event(
                    title,
                    description,
                    event_date,
                    reg_start,
                    reg_stop,
                    location,
                    max_participants
                )
                st.success("Event Submitted for Approval!")

#---------------------main Admin role----------------

if menu == "Admin":

    st.subheader("🛠 Main Admin Approval Panel")

    # Initialize session state
    if "main_admin" not in st.session_state:
        st.session_state.main_admin = None

    # ================= NOT LOGGED IN =================
    if st.session_state.main_admin is None:

        st.warning("Please Login as Main Admin")

        email = st.text_input("Admin Email", key="admin_email")
        password = st.text_input("Admin Password", type="password", key="admin_pass")

        if st.button("Admin Login"):

            admin = authenticate_main_admin(email, password)

            if admin:
                st.session_state.main_admin = {
                    "userid": admin[0],
                    "role": admin[1]
                }
                st.success("Main Admin Logged In Successfully")
                st.rerun()
            else:
                st.error("Invalid Admin Credentials")

    # ================= LOGGED IN =================
    else:

        st.success("Welcome Main Admin 👑")

        if st.button("Logout"):
            st.session_state.main_admin = None
            st.rerun()

        pending_events = get_pending_events()

        if pending_events:
            for event in pending_events:
                st.write(f"### {event['title']}")
                st.write(event['description'])
                st.write(f"📅 {event['event_date']}")

                col1, col2 = st.columns(2)

                with col1:
                    if st.button("Approve", key=f"approve_{event['event_id']}"):
                        approve_event(event["event_id"])
                        st.success("Event Approved")
                        st.rerun()


                with col2:
                   if st.button("Reject", key=f"reject_{event['event_id']}"):
                    reject_event(event["event_id"])
                    st.error("Event Rejected")
                    st.rerun()
        else:
            st.info("No Pending Events")


