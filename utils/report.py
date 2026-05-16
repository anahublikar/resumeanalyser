import re
from xml.sax.saxutils import escape
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from io import BytesIO

def sanitize_text_for_pdf(text):
    """
    Sanitizes text for ReportLab Paragraphs by escaping HTML entities
    and safely converting markdown bold to HTML bold.
    """
    if not text:
        return ""
    
    # 1. Escape basic HTML characters (&, <, >)
    text = escape(str(text))
    
    # 2. Convert markdown-style bold (**text**) to HTML bold (<b>text</b>)
    # We use a non-greedy regex to find pairs of ** and replace them.
    # This handles most cases cleanly.
    text = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', text)
    
    # 3. Handle malformed or single * if needed, but usually ** is the main concern.
    
    # 4. Final check for malformed <b> tags (e.g. <b>text<b> instead of <b>text</b>)
    # If we see <b> followed by another <b> without a </b>, we try to fix it.
    # However, re.sub with groups usually handles the pairs correctly.
    # A simple fallback is to count tags and close any open ones.
    open_tags = text.count('<b>')
    close_tags = text.count('</b>')
    if open_tags > close_tags:
        text += '</b>' * (open_tags - close_tags)
        
    return text

def generate_pdf_report(analysis_results, job_role, comparison_results=None):
    """
    Generates a PDF report using reportlab.
    
    Args:
        analysis_results (dict): The results from analyze_resume.
        job_role (str): The target job role.
        comparison_results (str): Optional comparison results string.
        
    Returns:
        bytes: The generated PDF content.
    """
    try:
        buffer = BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=letter)
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'TitleStyle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor("#0072FF"),
            spaceAfter=20,
            alignment=1  # Center
        )
        
        section_style = ParagraphStyle(
            'SectionStyle',
            parent=styles['Heading2'],
            fontSize=18,
            textColor=colors.HexColor("#00E5FF"),
            spaceBefore=15,
            spaceAfter=10
        )
        
        body_style = styles['BodyText']
        
        elements = []
        
        # Title
        elements.append(Paragraph(sanitize_text_for_pdf("AI Resume Analysis Report"), title_style))
        elements.append(Paragraph(sanitize_text_for_pdf(f"Target Role: {job_role}"), styles['Heading3']))
        elements.append(Spacer(1, 12))
        
        # ATS Score
        score = analysis_results.get('score', 0)
        strength = analysis_results.get('strength', 'N/A')
        
        score_data = [
            [Paragraph(f"<b>ATS Score:</b> {score}/100", body_style)],
            [Paragraph(f"<b>Resume Strength:</b> {strength}", body_style)]
        ]
        
        score_table = Table(score_data, colWidths=[400])
        score_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.whitesmoke),
            ('PADDING', (0, 0), (-1, -1), 10),
            ('BOX', (0, 0), (-1, -1), 1, colors.grey),
        ]))
        elements.append(score_table)
        elements.append(Spacer(1, 20))
        
        # Strengths (Found Skills)
        elements.append(Paragraph("Resume Strengths & Found Skills", section_style))
        found_skills = analysis_results.get('found_skills', [])
        if found_skills:
            for skill in found_skills:
                elements.append(Paragraph(f"• {sanitize_text_for_pdf(skill)}", body_style))
        else:
            elements.append(Paragraph("No specific skills identified.", body_style))
        elements.append(Spacer(1, 12))
        
        # Missing Skills
        elements.append(Paragraph("Missing Skills", section_style))
        missing_skills = analysis_results.get('missing_skills', [])
        if missing_skills:
            for skill in missing_skills:
                elements.append(Paragraph(f"• {sanitize_text_for_pdf(skill)}", body_style))
        else:
            elements.append(Paragraph("No missing skills identified for this role.", body_style))
        elements.append(Spacer(1, 12))
        
        # Recommendations
        elements.append(Paragraph("Actionable Recommendations", section_style))
        recommendations = analysis_results.get('recommendations', [])
        for rec in recommendations:
            rec_safe = sanitize_text_for_pdf(rec)
            elements.append(Paragraph(f"• {rec_safe}", body_style))
        elements.append(Spacer(1, 20))
        
        # Comparison Results (if available)
        if comparison_results:
            elements.append(Paragraph("Resume Comparison Analysis", section_style))
            comp_safe = sanitize_text_for_pdf(comparison_results).replace("\n", "<br/>")
            elements.append(Paragraph(comp_safe, body_style))
        
        # Build PDF
        doc.build(elements)
        
        pdf_content = buffer.getvalue()
        buffer.close()
        return pdf_content
    except Exception as e:
        print(f"Error generating PDF: {e}")
        return None
