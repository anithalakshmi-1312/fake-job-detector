import csv, random, os
random.seed(7)

scam_seed = [
 "Congratulations! You are selected for Infosys. Pay Rs 2500 registration fee to confirm your joining. Refundable after 1 month.",
 "Urgent! Work from home job. Earn Rs 5000 daily. Just like YouTube videos. Join our Telegram group now: bit.ly/earn5k",
 "Dear candidate, your offer letter is ready. Pay Rs 3000 for ID card and training kit. Limited seats, reply today only.",
 "TCS HR here. You are shortlisted without interview. Send Aadhaar and bank details to hr.tcs.careers@gmail.com",
 "Data entry job, no experience needed. Salary 40000 per month. Deposit Rs 1500 security amount to start.",
 "Hi, part time job. Daily 3000 to 8000 earning. Only 2 hours work. WhatsApp me now 98XXXXXX10",
 "Hi, your resume is selected by Wipro. Pay Rs 2000 joining fee now, offer letter will be sent in 2 days. Only few seats left.",
 "Sir, congratulations! Amazon work from home job available. Earn Rs 4000 daily. Registration fee only Rs 999. Today is the last date.",
 "You are directly selected at Wipro. No interview needed. Pay Rs 5000 training fee to confirm your job. Hurry up!",
 "Free laptop and 60000 salary for freshers. Pay Rs 4000 courier charge to receive laptop and offer letter.",
 "Your profile is shortlisted for Google internship. Click http://google-intern.xyz/apply and enter your net banking details for stipend.",
 "Job offer: Typing work from home. Earn 25000 weekly. Pay Rs 500 for software activation. Limited slots.",
 "Dear student, Zoho internship confirmed. Send Rs 1200 processing fee to this UPI id: hrzoho@paytm to receive joining letter.",
 "Bro, simple task job. Earn Rs 50 for every like and subscribe task. Deposit Rs 1000 first to unlock your tasks.",
 "Final reminder: your appointment letter will expire in 2 hours. Pay Rs 2999 now to avoid cancellation. Offer guaranteed.",
 "HCL walk-in cancelled. Direct joining available. Pay Rs 3500 for medical test and uniform before 5 PM today.",
 "Hello, I am recruiter from Dubai company. Salary 1 lakh per month. Visa processing fee Rs 15000 send immediately.",
 "Earn from home by rating products. Rs 800 per rating. Join VIP group by paying Rs 2000 and get double returns.",
 "Congrats! Selected as Flipkart delivery partner. Pay Rs 1800 for bag and ID. Reply YES to confirm. Offer ends tonight.",
 "Offer letter attached. Join within 24 hours. Send OTP received on your phone to verify your identity for salary account.",
 "We found your profile on Naukri. Salary 50000 job is ready. Send Rs 2000 security deposit, full refund guaranteed.",
 "Online job! Copy paste work. No investment? Just pay Rs 700 for registration, earn 30000 monthly. Limited offer.",
 "Dear sir, your interview is scheduled on Telegram only. Download this APK file to attend: http://hr-meet.in/app.apk",
 "Selected for Accenture trainee. Contact us on our personal Gmail address. Training material fee Rs 2200 required.",
 "Work from home, earn Rs 15000 weekly just by sharing links. Pay Rs 999 to get your unique link. 100% guaranteed income.",
]

genuine_seed = [
 "Dear candidate, thank you for applying to Zoho. Your online aptitude test is scheduled on 15 Dec at 10 AM. Link will be sent to your registered email. No fee is charged at any stage.",
 "Hi, this is Priya from TCS HR. Your technical interview is scheduled on Monday 11 AM via MS Teams. Please keep your resume and college ID ready.",
 "Your application for Software Engineer Intern at Freshworks has been received. We will get back within 10 working days. Regards, Talent Team.",
 "Congratulations. Based on your performance in the interview rounds, we are pleased to offer you the role of Associate Engineer. Offer letter from careers@infosys.com is attached. Please review and sign by 20 Dec.",
 "Reminder: campus placement drive by Cognizant on 18 Dec at your college seminar hall. Carry resume, 2 photos and mark sheets. Registration is free via placement cell.",
 "Hello, thanks for attending the HR round. Your documents verification is on 22 Dec at our Chennai office, Taramani. Please bring original certificates.",
 "Hello, your application for Zoho has been received. The interview date will be informed through your college placement cell. No fee is charged at any stage.",
 "Hi, your interview result will be sent by email in 3 days. Hiring process: aptitude, technical, HR. Please check our careers page for any questions.",
 "Dear student, internship program at our company starts on 2 Jan. Stipend Rs 15000 per month. Joining formalities will be shared by HR via official email.",
 "Your coding assessment on HackerRank is due on Friday 11:59 PM. Please use the link in the invitation email from our company domain. Contact us if any technical issue.",
 "Thank you for your interest in the Data Analyst position. Unfortunately we have moved ahead with other candidates. We will keep your profile for future openings.",
 "Hi team, the placement training session on aptitude and communication is on Saturday 9 AM in lab 3. Attendance is mandatory for all final year students.",
 "Offer update: your date of joining is 5 Jan. Please complete background verification form on the official portal using your company email. Laptop will be issued on day one.",
 "Your resume is shortlisted. Technical round is tomorrow 3 PM on Teams. The link is in the calendar invite. All the best!",
 "Greetings from Capgemini. Your pre-placement talk is on 14 Dec. Join using the link shared by your college placement officer. No payment is required.",
 "We would like to invite you for a second round discussion with the engineering manager. Please share your availability for this week.",
 "Dear intern, your internship certificate has been issued and sent to your registered email id. Thank you for your contributions.",
 "Hello, I saw your profile on LinkedIn. We have an opening for Python developer at our Coimbatore office. Share your updated resume if interested. We will schedule a call.",
 "Hi, please wear formal dress for the interview. Venue: Tidel Park, Block 4. Tell your name at the reception. Parking is available.",
 "Your application status has been updated to Under Review. You can track it on our careers portal anytime. Do not share your password with anyone.",
]

extra_scam = [
 "Dear candidate, you are selected for a government job. Pay Rs 3000 as file processing charge to get your appointment order.",
 "Hiring urgently for airport ground staff. Salary 35000 plus accommodation. Pay Rs 2500 for uniform and ID card to confirm.",
 "Hi, we have a part time online job for students. Earn Rs 2000 to 5000 per day. Message us on WhatsApp to start today.",
 "Your CV has been shortlisted by Amazon. To receive your joining kit, transfer Rs 1500 to the account number given below.",
 "Selected for Google work from home internship. Stipend 50000 per month. Click this link and enter your bank details to receive stipend: http://bit.ly/g00gle-intern",
 "Congratulations! You have won a job offer from Microsoft in our lucky draw. Send your Aadhaar number and Rs 999 to claim.",
 "We are hiring freshers for hotel jobs in Dubai. No experience needed. Visa and ticket fee Rs 20000 to be paid in advance.",
 "Job alert! Earn Rs 500 for every product you review on Amazon. Pay Rs 1000 to activate your account and start earning.",
 "Your interview is scheduled tomorrow. For online registration, pay Rs 799 on this UPI id: jobs@upi to get the interview link.",
 "Dear sir, you are selected for the post of office assistant. Salary 28000. Share your PAN card and bank passbook photo on WhatsApp today.",
 "HR department: your appointment letter is ready. A refundable security deposit of Rs 5000 is needed before we release it.",
 "Easy typing job at home. Get Rs 1000 for every 100 pages. Registration charges Rs 500 only. Limited vacancies, apply immediately.",
 "Hello, are you looking for a job? We offer direct joining in top MNC companies. Contact our agent on Telegram for details.",
 "Final warning: confirm your job application within 1 hour by sending Rs 1200 or your selection will be cancelled.",
 "Congratulations, you are selected as a brand promoter. Earn Rs 4000 daily. Buy our starter pack worth Rs 3000 to begin.",
 "Free job training and 100% placement guarantee. Pay Rs 15000 now and get a guaranteed job in 30 days or full refund.",
 "Dear student, you have been selected for a work from home job at Flipkart. Download this app from the link and share the OTP to register: http://flipkart-hr.top/app",
 "Bank job vacancy without exam. Direct appointment through our contact. Cost of the post is Rs 50000 only.",
 "Your resume matched our requirement. Please transfer Rs 600 as background verification charge to proceed with the offer.",
 "Online survey job. Earn Rs 100 for each survey. Withdraw anytime after you deposit Rs 2000 to unlock your wallet.",
 "Hi, I found your number on a job portal. We have an urgent opening, salary 45000. Reply with your photo and ID proof right now.",
 "Call center job in Chennai. Salary 25000. Pay Rs 3000 for training registration, amount will be returned after first month salary.",
 "Selected for Tata Consultancy Services! This is an automated message. Pay Rs 2100 using the link below to download your offer letter. http://tcs-offer.xyz/pay",
 "Part time job for housewives and students. Work 2 hours daily and earn Rs 20000 per month. Join our WhatsApp group now.",
 "Your profile is selected for a high salary job abroad. Contact our consultant today, passport copy and Rs 10000 advance required.",
]

extra_genuine = [
 "Hello, we are hiring Python developers for our Pune office. Please apply through the careers page on our official website.",
 "Dear candidate, your interview for the Software Trainee role is scheduled on 14 Dec at 2 PM. Please join using the Google Meet link sent to your registered email.",
 "Thank you for attending the interview. Unfortunately, you have not been shortlisted for the next round. We wish you all the best.",
 "Hi, please share your updated resume and your notice period so that we can move forward with the hiring process.",
 "Your application for the Web Developer role has been shortlisted. Our recruiter will call you tomorrow between 10 AM and 1 PM.",
 "Please carry the original Aadhaar card, PAN card and mark sheets for document verification on your joining day at our office.",
 "Dear students, registration for the coding contest is open until 20 Dec. Participation is free and certificates will be given to all participants.",
 "Congratulations! We are pleased to offer you the position of Junior Developer. The offer letter is attached in this email from hr@company.com. Kindly accept it on or before 20 Dec.",
 "Your internship at our company will begin on 4 Jan. Please report to the HR desk at 9:30 AM with your college ID card.",
 "This is a reminder that your online assessment link will expire on 13 Dec. Please complete it before the deadline using the link in your invitation email.",
 "Hi, I am a recruiter at Deloitte. I came across your profile on LinkedIn and would like to discuss an opening in our analytics team. Are you available for a call this week?",
 "Dear candidate, please find the interview schedule attached. The interview will be held at our Chennai office. Kindly confirm your attendance by replying to this email.",
 "Your salary will be credited to your bank account on the last working day of every month. Please submit your bank details through the HR portal after joining.",
 "We received your application for the Business Analyst position. Our team is reviewing it and will update you within two weeks.",
 "The campus placement orientation will be held on 16 Dec at 10 AM in the main auditorium. All final year students must attend.",
 "Welcome to the team! Your laptop and access card will be handed over by the admin team on your first day. Please bring two passport size photos.",
 "Dear candidate, your technical round has been rescheduled to 15 Dec at 11 AM. The meeting link remains the same as before.",
 "Thank you for your interest in our internship program. Please complete the online application form on our official website. There is no application fee.",
 "Hi, this is a gentle reminder to submit your pending documents to the HR team before 18 Dec so that we can complete your onboarding.",
 "Your offer has been extended for the role of Support Engineer with an annual package of 4.2 LPA. Please review the attached offer letter and reply with your acceptance.",
 "Hello, your referral has been received. Our talent acquisition team will contact you shortly regarding the next steps.",
 "Please note that the walk-in drive for freshers is on Saturday from 9 AM to 1 PM at our Coimbatore office. Bring your resume and a photo ID. No registration fee.",
 "Dear intern, please submit your weekly progress report to your mentor by Friday evening using the company email.",
 "We are pleased to inform you that you have cleared the HR round. The final decision will be communicated by email within five working days.",
 "Your background verification has been completed successfully. Your joining date is confirmed for 2 Jan. Please contact hr@company.com for any queries.",
]

scam_seed += extra_scam
genuine_seed += extra_genuine

companies = ["Infosys","TCS","Wipro","Zoho","Amazon","Google","HCL","Cognizant","Accenture","Flipkart","Capgemini","Tech Mahindra"]
fees = ["Rs 999","Rs 1500","Rs 2000","Rs 2500","Rs 3000","Rs 4500","Rs 5000"]
scam_tpl = [
 "Congratulations! You are selected for {c}. Pay {f} registration fee today to confirm. Limited seats.",
 "{c} urgent hiring. No interview. Send {f} as security deposit and get offer letter in 1 hour.",
 "Work from home job from {c}. Earn 5000 daily. Pay {f} for training kit. Join WhatsApp group now.",
 "{c} direct selection. No interview needed. Pay {f} fee and get your offer letter immediately. Today is the last date.",
 "Dear candidate, {c} HR contact only on Telegram. Pay {f} for ID card and uniform. Refundable after joining.",
 "Hurry! {c} job confirmed for you. Pay {f} processing fee now. Reply fast, offer expires tonight.",
]
gen_tpl = [
 "Dear candidate, thank you for applying to {c}. Your interview is scheduled on Monday at 11 AM on MS Teams. No fee is charged at any stage.",
 "Hi, {c} campus drive is on 18 Dec in your college. Register through your placement cell. Carry resume and ID card.",
 "Your application at {c} is under review. We will contact you from our official email domain within 7 working days.",
 "{c} technical round is tomorrow at 3 PM. The link is in the official email. Please bring a printed resume.",
 "Congratulations from {c}. Offer letter is attached from our official careers email. Please review and reply by Friday. Joining date is 5 Jan.",
 "Thank you for attending the {c} interview. Result will be shared within a week. Please do not pay money to anyone claiming to hire on our behalf.",
]

rows = [(m,1,"manual") for m in scam_seed] + [(m,0,"manual") for m in genuine_seed]
for _ in range(50):
    rows.append((random.choice(scam_tpl).format(c=random.choice(companies), f=random.choice(fees)),1,"template"))
    rows.append((random.choice(gen_tpl).format(c=random.choice(companies)),0,"template"))
random.shuffle(rows)
os.makedirs("data", exist_ok=True)
with open("data/messages.csv","w",newline="",encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["text","label","source"]); w.writerows(rows)
print(len(rows), "rows;", sum(r[1] for r in rows), "scam")