#!/usr/bin/env python3
"""
Simple HTTP Server for FingerTrack Keyboard
Run this to serve the web app locally
"""

import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

def main():
    # Get the current directory
    current_dir = Path(__file__).parent
    os.chdir(current_dir)
    
    # Set up the server
    PORT = 8000
    Handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"🎹 FingerTrack Keyboard Server")
            print(f"📡 Server running at: http://localhost:{PORT}")
            print(f"🌐 Opening browser automatically...")
            print(f"📁 Serving files from: {current_dir}")
            print(f"🛑 Press Ctrl+C to stop the server")
            print("-" * 50)
            
            # Open browser automatically
            webbrowser.open(f'http://localhost:{PORT}')
            
            # Start the server
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
    except OSError as e:
        if e.errno == 48:  # Address already in use
            print(f"❌ Port {PORT} is already in use!")
            print(f"💡 Try a different port or stop the existing server")
        else:
            print(f"❌ Error: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

if __name__ == "__main__":
    main() 