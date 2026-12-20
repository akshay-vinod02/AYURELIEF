from django.core.management.base import BaseCommand
from django.conf import settings
import os
from datetime import datetime


class Command(BaseCommand):
    help = 'View all contact messages saved to files'

    def add_arguments(self, parser):
        parser.add_argument(
            '--latest',
            action='store_true',
            help='Show only the latest message',
        )
        parser.add_argument(
            '--count',
            type=int,
            default=10,
            help='Number of latest messages to show (default: 10)',
        )

    def handle(self, *args, **options):
        messages_dir = os.path.join(settings.BASE_DIR, 'contact_messages')
        
        if not os.path.exists(messages_dir):
            self.stdout.write(
                self.style.WARNING('No contact messages directory found.')
            )
            return
        
        # Get all message files
        message_files = [f for f in os.listdir(messages_dir) if f.endswith('.txt')]
        
        if not message_files:
            self.stdout.write(
                self.style.WARNING('No contact messages found.')
            )
            return
        
        # Sort by filename (which includes timestamp)
        message_files.sort(reverse=True)
        
        if options['latest']:
            message_files = message_files[:1]
        else:
            message_files = message_files[:options['count']]
        
        self.stdout.write(
            self.style.SUCCESS(f'📧 Found {len(message_files)} contact message(s):')
        )
        self.stdout.write('=' * 60)
        
        for filename in message_files:
            filepath = os.path.join(messages_dir, filename)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                    self.stdout.write(content)
                    self.stdout.write('-' * 60)
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Error reading {filename}: {e}')
                )
        
        self.stdout.write(
            self.style.SUCCESS(f'Total messages displayed: {len(message_files)}')
        )
