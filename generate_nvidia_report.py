import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

pdf_path = "/data/home/.openclaw/workspace/nvidia_devops_roadmap.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=letter,
                        rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    'TitleStyle',
    parent=styles['Heading1'],
    fontName='Helvetica-Bold',
    fontSize=22,
    leading=28,
    textColor=colors.HexColor('#76B900'), # NVIDIA Green
    spaceAfter=10
)

subtitle_style = ParagraphStyle(
    'SubtitleStyle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=14,
    leading=18,
    textColor=colors.HexColor('#374151'),
    spaceAfter=20
)

heading_style = ParagraphStyle(
    'HeadingStyle',
    parent=styles['Heading2'],
    fontName='Helvetica-Bold',
    fontSize=16,
    leading=22,
    textColor=colors.HexColor('#1E3A8A'),
    spaceBefore=12,
    spaceAfter=8
)

body_style = ParagraphStyle(
    'BodyStyle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=11,
    leading=16,
    textColor=colors.HexColor('#1F2937'),
    spaceAfter=6
)

bullet_style = ParagraphStyle(
    'BulletStyle',
    parent=body_style,
    leftIndent=15,
    spaceAfter=4
)

story = []

# Title & Intro
story.append(Paragraph("NVIDIA DevOps & Infrastructure Engineering", title_style))
story.append(Paragraph("Targeted Internship Preparation & Learning Roadmap", subtitle_style))
story.append(Paragraph("<b>Objective:</b> Equip yourself with the exact systems, containerization, CI/CD, and low-level Linux skills required for infrastructure and release engineering roles at NVIDIA (Bengaluru / Hyderabad).", body_style))
story.append(Spacer(1, 10))

# Module 1: Linux & Systems
story.append(Paragraph("Phase 1: Advanced Linux & Operating Systems", heading_style))
story.append(Paragraph("NVIDIA builds high-performance hardware, so their infrastructure engineers must understand how software interacts closely with the OS kernel.", body_style))
story.append(Paragraph("• <b>Linux Internals:</b> Process management, signals, memory allocation, and CPU scheduling.", bullet_style))
story.append(Paragraph("• <b>Networking:</b> TCP/IP stack, sockets, DNS, iptables, and diagnosing latency issues.", bullet_style))
story.append(Paragraph("• <b>Scripting:</b> Advanced Bash scripting and Python automation for log parsing and health checks.", bullet_style))

# Module 2: Containers & Orchestration
story.append(Paragraph("Phase 2: Containerization & Orchestration (Docker & K8s)", heading_style))
story.append(Paragraph("Managing massive compute clusters requires robust container scaling.", body_style))
story.append(Paragraph("• <b>Docker:</b> Writing optimized multi-stage Dockerfiles, managing volumes, and container networking.", bullet_style))
story.append(Paragraph("• <b>Kubernetes (K8s):</b> Pods, deployments, services, ingress, and resource limits (crucial for GPU workload orchestration).", bullet_style))

# Module 3: CI/CD & Build Infrastructure
story.append(Paragraph("Phase 3: CI/CD & Large-Scale Build Systems", heading_style))
story.append(Paragraph("NVIDIA handles massive C/C++ and CUDA codebases requiring robust release pipelines.", body_style))
story.append(Paragraph("• <b>Build Tools:</b> Familiarity with Make, CMake, and compiler toolchains.", bullet_style))
story.append(Paragraph("• <b>CI/CD Pipelines:</b> GitHub Actions, Jenkins, automated testing farms, and artifact management.", bullet_style))

# Module 4: Interview Preparation
story.append(Paragraph("Phase 4: NVIDIA Interview Preparation Strategy", heading_style))
story.append(Paragraph("<b>1. Technical Troubleshooting Rounds:</b> Be prepared for live Linux debugging scenarios (e.g., 'A server is running out of memory, how do you diagnose it?').", bullet_style))
story.append(Paragraph("<b>2. Coding & Scripting:</b> Python or Bash scripting tests focusing on automation, string manipulation, and system logs.", bullet_style))
story.append(Paragraph("<b>3. System Design:</b> Scaling a build system or designing an automated deployment pipeline for distributed workloads.", bullet_style))
story.append(Paragraph("<b>4. Behavioral:</b> Emphasize problem-solving, ownership, and attention to detail.", bullet_style))

doc.build(story)
print("NVIDIA DevOps roadmap PDF generated successfully.")
