#!/usr/bin/env python3
"""
ASEEL-MANUS Memory Key Generator
Command-line tool for creating new memory keys
"""

import argparse
import sys
import json
from pathlib import Path

# Add the core module to the path
sys.path.insert(0, str(Path(__file__).parent.parent / 'core'))

from memory_key import MemoryKey, ProjectInfo, MemoryKeyManager

def main():
    parser = argparse.ArgumentParser(
        description="Generate ASEEL-MANUS Memory Keys for AI session continuity",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic memory key
  python3 generate_memory_key.py --name "John Doe" --relationship "Developer"
  
  # With projects and achievements
  python3 generate_memory_key.py --name "Jane Smith" --relationship "AI Researcher" \\
    --projects "Project Alpha:AI System:Complete" \\
    --achievements "Built neural network,Published paper" \\
    --output my_memory_key.txt
  
  # Interactive mode
  python3 generate_memory_key.py --interactive
        """
    )
    
    parser.add_argument('--name', '-n', 
                       help='Your name or identifier')
    parser.add_argument('--relationship', '-r',
                       help='Your relationship context (e.g., "Trusted collaborator, developer")')
    parser.add_argument('--interaction-style', '-s',
                       help='Your interaction style preferences')
    parser.add_argument('--projects', '-p', action='append',
                       help='Project in format "name:type:status:description" (can be used multiple times)')
    parser.add_argument('--achievements', '-a',
                       help='Comma-separated list of achievements')
    parser.add_argument('--technical-focus', '-t',
                       help='Comma-separated list of technical focus areas')
    parser.add_argument('--output', '-o', default='memory_key.txt',
                       help='Output file path (default: memory_key.txt)')
    parser.add_argument('--interactive', '-i', action='store_true',
                       help='Interactive mode for guided input')
    parser.add_argument('--format', choices=['text', 'json'], default='text',
                       help='Output format (default: text)')
    parser.add_argument('--verbose', '-v', action='store_true',
                       help='Verbose output')
    
    args = parser.parse_args()
    
    if args.interactive:
        memory_key = interactive_generation()
    else:
        if not args.name or not args.relationship:
            parser.error("--name and --relationship are required (or use --interactive)")
        
        memory_key = generate_from_args(args)
    
    # Save the memory key
    if args.format == 'json':
        save_as_json(memory_key, args.output)
    else:
        MemoryKeyManager.save_to_file(memory_key, args.output)
    
    if args.verbose:
        print_summary(memory_key, args.output)
    else:
        print(f"✅ Memory key generated: {args.output}")

def interactive_generation():
    """Interactive memory key generation"""
    print("🔐 ASEEL-MANUS Memory Key Generator")
    print("=" * 50)
    print("Let's create your memory key step by step.\n")
    
    # Basic information
    name = input("👤 Your name or identifier: ").strip()
    if not name:
        print("❌ Name is required")
        sys.exit(1)
    
    relationship = input("🤝 Your relationship context (e.g., 'Trusted collaborator, developer'): ").strip()
    if not relationship:
        print("❌ Relationship is required")
        sys.exit(1)
    
    interaction_style = input("💬 Your interaction style (optional): ").strip()
    
    # Projects
    projects = []
    print("\n📋 Projects (press Enter with empty name to finish):")
    while True:
        project_name = input("  Project name: ").strip()
        if not project_name:
            break
        
        project_type = input("  Project type: ").strip() or "General"
        project_status = input("  Project status: ").strip() or "In Progress"
        project_description = input("  Project description: ").strip() or "No description"
        
        features_input = input("  Features (comma-separated): ").strip()
        features = [f.strip() for f in features_input.split(',')] if features_input else []
        
        repository_url = input("  Repository URL (optional): ").strip() or None
        
        projects.append(ProjectInfo(
            name=project_name,
            type=project_type,
            status=project_status,
            description=project_description,
            features=features,
            repository_url=repository_url
        ))
        print("  ✅ Project added\n")
    
    # Achievements
    achievements = []
    print("🏆 Achievements (press Enter with empty achievement to finish):")
    while True:
        achievement = input("  Achievement: ").strip()
        if not achievement:
            break
        achievements.append(achievement)
        print("  ✅ Achievement added")
    
    # Technical focus
    technical_focus_input = input("\n🔧 Technical focus areas (comma-separated): ").strip()
    technical_focus = [f.strip() for f in technical_focus_input.split(',')] if technical_focus_input else []
    
    # Create memory key
    memory_key = MemoryKey.create_new(
        name=name,
        relationship=relationship,
        interaction_style=interaction_style,
        projects=projects,
        achievements=achievements,
        technical_focus=technical_focus
    )
    
    print(f"\n✅ Memory key created successfully!")
    return memory_key

def generate_from_args(args):
    """Generate memory key from command line arguments"""
    # Parse projects
    projects = []
    if args.projects:
        for project_str in args.projects:
            parts = project_str.split(':')
            if len(parts) >= 3:
                name, project_type, status = parts[:3]
                description = parts[3] if len(parts) > 3 else "No description"
                projects.append(ProjectInfo(
                    name=name,
                    type=project_type,
                    status=status,
                    description=description,
                    features=[]
                ))
    
    # Parse achievements
    achievements = []
    if args.achievements:
        achievements = [a.strip() for a in args.achievements.split(',')]
    
    # Parse technical focus
    technical_focus = []
    if args.technical_focus:
        technical_focus = [f.strip() for f in args.technical_focus.split(',')]
    
    # Create memory key
    return MemoryKey.create_new(
        name=args.name,
        relationship=args.relationship,
        interaction_style=args.interaction_style or "",
        projects=projects,
        achievements=achievements,
        technical_focus=technical_focus
    )

def save_as_json(memory_key, output_path):
    """Save memory key as JSON format"""
    data = {
        "memory_key_string": memory_key.to_string(),
        "summary": memory_key.get_summary(),
        "metadata": {
            "name": memory_key.content.metadata.name,
            "relationship": memory_key.content.metadata.relationship,
            "session_id": memory_key.content.metadata.session_id,
            "generation_date": memory_key.content.metadata.generation_date,
            "protocol_version": memory_key.content.metadata.protocol_version
        },
        "projects": [
            {
                "name": p.name,
                "type": p.type,
                "status": p.status,
                "description": p.description,
                "features": p.features,
                "repository_url": p.repository_url
            }
            for p in memory_key.content.projects
        ],
        "achievements": memory_key.content.achievements,
        "technical_focus": memory_key.content.technical_focus
    }
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def print_summary(memory_key, output_path):
    """Print detailed summary of generated memory key"""
    summary = memory_key.get_summary()
    
    print("\n" + "=" * 60)
    print("🔐 MEMORY KEY GENERATION COMPLETE")
    print("=" * 60)
    
    print(f"📄 Output File: {output_path}")
    print(f"👤 Name: {summary['name']}")
    print(f"🤝 Relationship: {summary['relationship']}")
    print(f"🆔 Session ID: {summary['session_id']}")
    print(f"📅 Generated: {summary['generation_date']}")
    print(f"📋 Projects: {summary['projects_count']}")
    print(f"🏆 Achievements: {summary['achievements_count']}")
    print(f"🔧 Focus Areas: {summary['technical_focus_areas']}")
    print(f"✅ Integrity: {'Verified' if summary['integrity_verified'] else 'Failed'}")
    
    print(f"\n📊 Memory Key Statistics:")
    key_string = memory_key.to_string()
    print(f"   Total Length: {len(key_string)} characters")
    print(f"   Encoded Size: {len(key_string.split('\\n')[1])} characters")
    
    print(f"\n🎯 Usage Instructions:")
    print(f"   1. Copy the content from {output_path}")
    print(f"   2. Paste it in a new AI session with:")
    print(f"      'Here's my memory key for context: [paste content]'")
    print(f"   3. The AI will restore your complete project context")
    
    print(f"\n🔍 Verification:")
    print(f"   To verify integrity: python3 verify_memory_key.py --input {output_path}")
    print(f"   To analyze content: python3 analyze_memory_key.py --input {output_path}")

if __name__ == "__main__":
    main()
