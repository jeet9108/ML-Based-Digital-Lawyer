"""Curated labeled dataset and statutory awareness metadata for legal query classification."""

LEGAL_DOMAIN_GUIDANCE = {
    "Consumer Protection": {
        "statute": "Consumer Protection Act, 2019",
        "next_steps": [
            "Preserve invoices, payment receipts, warranty cards, and written complaint screenshots.",
            "Send a formal written grievance to the seller/service provider grievance officer.",
            "Escalate to the National Consumer Helpline (1915) or file via e-Daakhil if unresolved.",
        ],
    },
    "Cyber Law & IT Act": {
        "statute": "Information Technology Act, 2000 (Sections 43, 66C, 66D)",
        "next_steps": [
            "Immediately preserve URLs, transaction IDs, headers, and chat screenshots.",
            "Report financial cyber fraud on cybercrime.gov.in or call 1930 promptly.",
            "Notify your bank/payment provider to freeze disputed transactions.",
        ],
    },
    "Employment & Labour": {
        "statute": "Payment of Wages Act / Industrial Disputes & Shops & Establishments Acts",
        "next_steps": [
            "Collect offer letter, appointment letter, payslips, and attendance/email records.",
            "Issue a polite written demand for unpaid dues or relieving documentation to HR.",
            "Approach the Labour Commissioner if statutory wages or notice dues remain unpaid.",
        ],
    },
    "Tenancy & Property": {
        "statute": "Model Tenancy Act / State Rent Control & Transfer of Property Act",
        "next_steps": [
            "Review registered leave-and-license or rent agreement clauses on notice & deposit.",
            "Document handover condition with timestamped photos and utility clearance receipts.",
            "Send a formal legal notice if security deposit is wrongfully withheld.",
        ],
    },
    "Contract & Commercial": {
        "statute": "Indian Contract Act, 1872",
        "next_steps": [
            "Review breach, termination, indemnity, and dispute-resolution clauses in the agreement.",
            "Compile signed SOWs, invoices, and written correspondence showing performance.",
            "Issue a formal notice of breach requesting cure within a specified timeline.",
        ],
    },
    "Traffic & Motor Vehicles": {
        "statute": "Motor Vehicles Act, 1988 (Amended 2019)",
        "next_steps": [
            "Verify e-challan details, timestamp, and photographic evidence on Parivahan.",
            "Keep valid RC, driving license, insurance, and PUC records ready for contest.",
            "Contest wrongful challans through the virtual traffic court or local magistrate.",
        ],
    },
}

TRAINING_SAMPLES = [
    # Consumer Protection
    ("Online shopping app delivered a defective laptop and refuses to refund my money", "Consumer Protection"),
    ("Seller sold expired food product and customer support ignored my replacement request", "Consumer Protection"),
    ("Brand denied warranty repair for my phone within six months of purchase", "Consumer Protection"),
    ("Airline cancelled domestic flight without notice and refused ticket refund", "Consumer Protection"),
    ("E-commerce portal charged extra hidden fees and delivered broken furniture", "Consumer Protection"),
    ("Telecom company billed me for services I never subscribed to", "Consumer Protection"),
    ("Gym closed permanently after taking annual membership fee without refund", "Consumer Protection"),
    ("Defective refrigerator stopped cooling and technician never came", "Consumer Protection"),
    ("Courier lost my insured parcel and refuses refund compensation", "Consumer Protection"),
    ("Seller sold defective appliance and refused consumer refund replacement", "Consumer Protection"),

    # Cyber Law & IT Act
    ("Someone hacked my Instagram account and is blackmailing my contacts for money", "Cyber Law & IT Act"),
    ("Unknown person stole OTP and transferred money from my UPI bank account", "Cyber Law & IT Act"),
    ("Fake phishing website cloned our company domain to steal customer passwords", "Cyber Law & IT Act"),
    ("Someone created an impersonation profile using my photos online", "Cyber Law & IT Act"),
    ("Ransomware encrypted office server files and attacker demands cryptocurrency", "Cyber Law & IT Act"),
    ("Scammer tricked me on WhatsApp job scam and took UPI payment", "Cyber Law & IT Act"),
    ("Unauthorized access to my email account and password changed", "Cyber Law & IT Act"),
    ("Online cyberbullying and morphed images circulated on social media", "Cyber Law & IT Act"),
    ("Credit card skimmed online with unauthorized international transactions", "Cyber Law & IT Act"),
    ("Data breach leaked customer personal records from web portal", "Cyber Law & IT Act"),

    # Employment & Labour
    ("Employer did not pay my salary for the last two months after resignation", "Employment & Labour"),
    ("Company terminated me without notice period or severance pay", "Employment & Labour"),
    ("Manager is withholding my experience letter and relieving certificate", "Employment & Labour"),
    ("Internship stipend promised in offer letter was never paid by startup", "Employment & Labour"),
    ("Employer deducted provident fund from salary but did not deposit PF", "Employment & Labour"),
    ("Forced overtime at factory without overtime wages or weekly off", "Employment & Labour"),
    ("Wrongful dismissal during probation without written reason", "Employment & Labour"),
    ("Workplace harassment complaint ignored by company HR department", "Employment & Labour"),
    ("Employer refusing full and final settlement after serving notice period", "Employment & Labour"),
    ("Non-compete clause in employment contract threatening legal action", "Employment & Labour"),

    # Tenancy & Property
    ("Landlord is refusing to return my security deposit after I vacated the flat", "Tenancy & Property"),
    ("Owner increased rent abruptly without following rent agreement terms", "Tenancy & Property"),
    ("Landlord cut water and electricity supply to force illegal eviction", "Tenancy & Property"),
    ("Tenant stopped paying monthly rent for four months and refuses to vacate", "Tenancy & Property"),
    ("Dispute over ancestral property partition among family co-owners", "Tenancy & Property"),
    ("Housing society charging arbitrary penalty without general body approval", "Tenancy & Property"),
    ("Broker took advance token amount and disappeared without lease agreement", "Tenancy & Property"),
    ("Neighbour encroached onto our boundary wall and plot area", "Tenancy & Property"),
    ("Landlord entering rented apartment without prior notice or permission", "Tenancy & Property"),
    ("Registered leave and license agreement renewal dispute with owner", "Tenancy & Property"),

    # Contract & Commercial
    ("Client refused to pay invoice after software project delivery despite signed contract", "Contract & Commercial"),
    ("Vendor breached supply agreement and failed to deliver raw materials on deadline", "Contract & Commercial"),
    ("Business partner violated non-disclosure agreement and shared trade secrets", "Contract & Commercial"),
    ("Freelance developer abandoned project halfway after taking advance payment", "Contract & Commercial"),
    ("Distributor broke exclusivity clause in commercial partnership deed", "Contract & Commercial"),
    ("Breach of service level agreement causing downtime and financial loss", "Contract & Commercial"),
    ("Supplier sent substandard goods violating purchase order specifications", "Contract & Commercial"),
    ("Cheque issued by client for commercial invoice bounced due to insufficient funds", "Contract & Commercial"),
    ("Co-founder breach of shareholder contract and commercial equity agreement", "Contract & Commercial"),
    ("SaaS vendor breached annual commercial contract without refund", "Contract & Commercial"),

    # Traffic & Motor Vehicles
    ("Received a wrong traffic e-challan when my car was parked at home", "Traffic & Motor Vehicles"),
    ("Hit and run bike accident injury insurance claim procedure", "Traffic & Motor Vehicles"),
    ("Traffic police seized my two wheeler despite showing DigiLocker driving license", "Traffic & Motor Vehicles"),
    ("Insurance company rejected car accident repair claim without survey", "Traffic & Motor Vehicles"),
    ("Speed camera challan issued with mismatched vehicle number plate", "Traffic & Motor Vehicles"),
    ("Motor accident claims tribunal compensation for road collision", "Traffic & Motor Vehicles"),
    ("Driving without valid PUC certificate penalty and court notice", "Traffic & Motor Vehicles"),
    ("Third party vehicle damage settlement after highway collision", "Traffic & Motor Vehicles"),
    ("Wrongful towing of parked vehicle from non-restricted street", "Traffic & Motor Vehicles"),
    ("Expired motor insurance renewal grace period after minor accident", "Traffic & Motor Vehicles"),
]
