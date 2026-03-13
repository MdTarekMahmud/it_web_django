from django.shortcuts import render


SITE_CONTEXT = {
    "company_name": "NexaGrid IT",
    "tagline": "Smart software, secure infrastructure, and dependable support.",
}


def home(request):
    context = {
        **SITE_CONTEXT,
        "page_title": "Modern IT Solutions for Growing Teams",
        "hero_title": "Modern IT systems for companies that need speed, security, and stability.",
        "hero_intro": "We design business websites, cloud infrastructure, and support workflows that help teams move faster without sacrificing reliability.",
        "services": [
            {
                "title": "Custom Web Development",
                "description": "Build fast, reliable platforms for clients, teams, and internal operations.",
                "meta": "Apps, portals, business sites",
            },
            {
                "title": "Cloud & DevOps",
                "description": "Automate deployments, improve uptime, and keep delivery predictable.",
                "meta": "CI/CD, hosting, observability",
            },
            {
                "title": "Cybersecurity",
                "description": "Reduce risk with audits, hardening, monitoring, and response planning.",
                "meta": "Reviews, response, protection",
            },
        ],
        "highlights": [
            "24/7 technical support for critical business systems",
            "Deployment pipelines tailored for startups and SMEs",
            "Clear project communication from discovery to launch",
        ],
        "stats": [
            {"value": "99.9%", "label": "Infrastructure reliability target"},
            {"value": "< 15m", "label": "Response time for urgent support"},
            {"value": "3-stage", "label": "Delivery model from planning to launch"},
        ],
        "process_steps": [
            {"title": "Assess", "description": "We audit your current stack, risks, and priorities."},
            {"title": "Build", "description": "We ship clean systems with speed and operational clarity."},
            {"title": "Support", "description": "We stay involved with maintenance, monitoring, and iteration."},
        ],
        "hero_points": [
            "Launch-ready web platforms",
            "Secure cloud environments",
            "Dependable ongoing support",
        ],
    }
    return render(request, "website/home.html", context)


def services(request):
    context = {
        **SITE_CONTEXT,
        "page_title": "Our Services",
        "service_groups": [
            {
                "name": "Software Engineering",
                "items": ["Business websites", "Client portals", "Internal dashboards"],
                "description": "User-facing experiences and internal tools that stay maintainable as your team grows.",
            },
            {
                "name": "Infrastructure",
                "items": ["Cloud migration", "Server setup", "Monitoring and backups"],
                "description": "Production-ready environments with uptime, visibility, and sensible operational guardrails.",
            },
            {
                "name": "Support",
                "items": ["Help desk", "Maintenance plans", "Security reviews"],
                "description": "Ongoing technical partnership for businesses that cannot afford avoidable downtime.",
            },
        ],
        "service_points": [
            "Architecture planning aligned to business goals",
            "Lean execution with clear milestones and reporting",
            "Post-launch support designed around continuity",
        ],
    }
    return render(request, "website/services.html", context)


def about(request):
    context = {
        **SITE_CONTEXT,
        "page_title": "About Us",
        "principles": [
            "Clarity over technical noise",
            "Reliable systems over flashy complexity",
            "Long-term maintainability over short-term hacks",
        ],
    }
    return render(request, "website/about.html", context)


def contact(request):
    context = {
        **SITE_CONTEXT,
        "page_title": "Contact",
        "email": "hello@nexagrid.example",
        "phone": "+880 1234-567890",
        "contact_points": [
            "Discovery calls for new projects",
            "Infrastructure and security consultations",
            "Ongoing support partnerships for growing teams",
        ],
    }
    return render(request, "website/contact.html", context)
