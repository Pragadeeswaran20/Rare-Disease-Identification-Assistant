#!/usr/bin/env python
"""
Utility script for database management
"""
import sys
sys.path.insert(0, '.')

from backend.database import init_db, get_db_session
from backend.models import Disease, Symptom
import click

@click.group()
def cli():
    """Database management CLI"""
    pass

@cli.command()
def init():
    """Initialize the database"""
    click.echo("Initializing database...")
    init_db()
    click.echo("✓ Database initialized successfully!")

@cli.command()
def reset():
    """Reset the database (DELETE ALL DATA)"""
    if click.confirm('Are you sure? This will DELETE all data!'):
        import os
        db_file = 'backend/rare_diseases.db'
        if os.path.exists(db_file):
            os.remove(db_file)
            click.echo(f"✓ Deleted {db_file}")
        init_db()
        click.echo("✓ Database reset successfully!")

@cli.command()
def stats():
    """Show database statistics"""
    session = get_db_session()
    disease_count = session.query(Disease).count()
    symptom_count = session.query(Symptom).count()
    session.close()
    
    click.echo(f"Database Statistics:")
    click.echo(f"  Diseases: {disease_count}")
    click.echo(f"  Symptoms: {symptom_count}")

@cli.command()
def list_diseases():
    """List all diseases"""
    session = get_db_session()
    diseases = session.query(Disease).all()
    
    click.echo("Diseases:")
    for disease in diseases:
        click.echo(f"  {disease.id}: {disease.name} ({len(disease.symptoms)} symptoms)")
    
    session.close()

@cli.command()
def list_symptoms():
    """List all symptoms"""
    session = get_db_session()
    symptoms = session.query(Symptom).all()
    
    click.echo("Symptoms:")
    for symptom in symptoms:
        click.echo(f"  {symptom.id}: {symptom.name} ({symptom.category})")
    
    session.close()

if __name__ == '__main__':
    cli()
