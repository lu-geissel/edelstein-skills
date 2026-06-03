#!/usr/bin/env python3
"""
Template filler for video scripts.
Fills the Ideenboard template with script data while preserving all formatting.
"""
import sys
import os
from docx import Document
from docx.shared import Pt

def fill_template(company_name, stil, gebuchte_option, stimmung, woerter, scenes, output_dir="/mnt/user-data/outputs", creator=None):
    """
    Fill the template with script data.

    Args:
        company_name: Company name for filename (will be sanitized)
        stil: Video style (e.g. "Cartoon" or from briefing)
        gebuchte_option: Booked duration option (e.g. "60 Sekunden")
        stimmung: Mood/tone from briefing
        woerter: Total word count
        scenes: List of tuples (scene_num, sprechertext, animation)
        output_dir: Output directory path
        creator: Creator name for the CREATOR cell. If None, falls back to the
            CREATOR environment variable, then to the default "Creator".

    Returns:
        Path to saved document
    """
    # Resolve creator: explicit arg > CREATOR env var > neutral default
    if creator is None:
        creator = os.environ.get("CREATOR", "Creator")
    # Get skill directory
    skill_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    template_path = os.path.join(skill_dir, "assets", "template.docx")
    
    # Load template
    doc = Document(template_path)
    
    # Sanitize company name for filename
    safe_company_name = company_name.replace(" ", "_").replace("/", "_")
    
    # Table 1: Metadata
    table1 = doc.tables[0]
    
    # Row 0: STIL
    cell_stil = table1.rows[0].cells[1]
    cell_stil.paragraphs[0].clear()
    run = cell_stil.paragraphs[0].add_run(stil)
    run.font.name = "Helvetica Neue Light"
    run.font.size = Pt(10)
    
    # Row 1: GEBUCHTE OPTION
    cell_option = table1.rows[1].cells[1]
    cell_option.paragraphs[0].clear()
    run = cell_option.paragraphs[0].add_run(gebuchte_option)
    run.font.name = "Helvetica Neue Light"
    run.font.size = Pt(10)
    
    # Row 2: SPRECHER*IN (always "Noch offen")
    cell_sprecher = table1.rows[2].cells[1]
    cell_sprecher.paragraphs[0].clear()
    run = cell_sprecher.paragraphs[0].add_run("Noch offen")
    run.font.name = "Helvetica Neue Light"
    run.font.size = Pt(10)
    
    # Row 3: STIMMUNG
    cell_stimmung = table1.rows[3].cells[1]
    cell_stimmung.paragraphs[0].clear()
    run = cell_stimmung.paragraphs[0].add_run(stimmung)
    run.font.name = "Helvetica Neue Light"
    run.font.size = Pt(10)
    
    # Row 4: WÖRTER
    cell_woerter = table1.rows[4].cells[1]
    cell_woerter.paragraphs[0].clear()
    run = cell_woerter.paragraphs[0].add_run(str(woerter))
    run.font.name = "Helvetica Neue Light"
    run.font.size = Pt(10)
    
    # Row 5: CREATOR (configurable via --creator arg or CREATOR env var)
    cell_creator = table1.rows[5].cells[1]
    cell_creator.paragraphs[0].clear()
    run = cell_creator.paragraphs[0].add_run(creator)
    run.font.name = "Helvetica Neue Light"
    run.font.size = Pt(10)
    
    # Table 2: Script
    table2 = doc.tables[1]
    
    # Fill scenes (starting from row 1, row 0 is header)
    for i, (scene_num, sprechertext, animation) in enumerate(scenes):
        row_idx = i + 1
        if row_idx < len(table2.rows):
            # Column 0: Scene number
            cell_num = table2.rows[row_idx].cells[0]
            cell_num.paragraphs[0].clear()
            run_num = cell_num.paragraphs[0].add_run(str(scene_num))
            run_num.font.name = "Helvetica Neue Light"
            run_num.font.size = Pt(10)
            
            # Column 1: Sprechertext
            cell_text = table2.rows[row_idx].cells[1]
            cell_text.paragraphs[0].clear()
            run_text = cell_text.paragraphs[0].add_run(sprechertext)
            run_text.font.name = "Helvetica Neue Light"
            run_text.font.size = Pt(10)
            
            # Column 2: Animation (italic)
            cell_anim = table2.rows[row_idx].cells[2]
            cell_anim.paragraphs[0].clear()
            run_anim = cell_anim.paragraphs[0].add_run(animation)
            run_anim.font.name = "Helvetica Neue Light"
            run_anim.font.size = Pt(10)
            run_anim.italic = True
            
            # Column 3: Screens - leave empty
    
    # Save document
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, f"{safe_company_name}_IB_v01.docx")
    doc.save(output_path)
    
    return output_path

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="Fill the video script template. Typically called from the "
                    "skill workflow, not directly."
    )
    parser.add_argument("company_name", help="Company name for the filename")
    parser.add_argument(
        "--creator",
        default=None,
        help="Creator name for the CREATOR cell. Defaults to the CREATOR "
             "environment variable, or \"Creator\" if unset.",
    )
    args = parser.parse_args()

    company_name = args.company_name

    # Placeholder data for testing
    scenes = [
        ("1", "Test scene 1", "Test animation 1"),
        ("2", "Test scene 2", "Test animation 2"),
    ]

    output_path = fill_template(
        company_name=company_name,
        stil="Cartoon",
        gebuchte_option="60 Sekunden",
        stimmung="Test mood",
        woerter=100,
        scenes=scenes,
        creator=args.creator,
    )
    
    print(f"✅ Template filled successfully: {output_path}")
