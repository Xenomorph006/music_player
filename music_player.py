import pygame
import time
import os
import json
from pathlib import Path

class LofiMusicPlayer:
    def __init__(self, music_folder="music_folder"):
        self.music_folder = music_folder
        self.tokens = {}
        self.is_playing = False
        self.current_iteration = 0
        self.total_iterations = 0
        
        # Create music folder if it doesn't exist
        Path(self.music_folder).mkdir(exist_ok=True)
        
        # Initialize pygame mixer
        pygame.mixer.init()
        
        # Load or create token mappings for your lofi songs
        self.load_tokens()
    
    def load_tokens(self):
        """Load token mappings from JSON file or create default lofi tokens"""
        token_file = "lofi_tokens.json"
        if os.path.exists(token_file):
            with open(token_file, 'r') as f:
                self.tokens = json.load(f)
            print("Loaded existing token mappings!")
        else:
            # Create token mappings for your lofi songs
            self.tokens = {
                "NIGHT001": "night_lofi.mp3",
                "CALM002": "calm_lofi.mp3", 
                "RAINY003": "rainy_lofi.mp3",
                "SPRING004": "spring_lofi.mp3",
                "AMBIENT005": "ambient_lofi.mp3"
            }
            self.save_tokens()
            print("Created new token mappings for your lofi songs!")
        
        self.display_available_tokens()
    
    def save_tokens(self):
        """Save token mappings to JSON file"""
        with open("lofi_tokens.json", 'w') as f:
            json.dump(self.tokens, f, indent=4)
    
    def display_available_tokens(self):
        """Display all available tokens with status"""
        print("\n" + "🎵 AVAILABLE LOFI TOKENS 🎵")
        print("=" * 40)
        for token, filename in self.tokens.items():
            file_path = os.path.join(self.music_folder, filename)
            file_exists = os.path.exists(file_path)
            status = "✅ READY" if file_exists else "❌ FILE MISSING"
            print(f"  🎧 {token} -> {filename:20} {status}")
    
    def verify_song_files(self):
        """Check if all MP3 files are in the music folder"""
        print("\n🔍 VERIFYING SONG FILES:")
        print("-" * 30)
        missing_files = []
        
        for token, filename in self.tokens.items():
            file_path = os.path.join(self.music_folder, filename)
            if os.path.exists(file_path):
                print(f"  ✅ {filename} - Found")
            else:
                print(f"  ❌ {filename} - Missing")
                missing_files.append(filename)
        
        if missing_files:
            print(f"\n⚠️  Warning: {len(missing_files)} file(s) missing from music_folder/")
            print("Please make sure these files are in the music_folder directory:")
            for missing in missing_files:
                print(f"   - {missing}")
        else:
            print("\n🎉 All song files are ready to play!")
        
        return len(missing_files) == 0
    
    def play_with_token(self, token, iterations=1):
        """Play music based on token for specified iterations (0 for infinite loop)"""
        token = token.upper()
        
        if token not in self.tokens:
            print(f"❌ Error: Token '{token}' not found!")
            self.display_available_tokens()
            return False
        
        filename = self.tokens[token]
        file_path = os.path.join(self.music_folder, filename)
        
        if not os.path.exists(file_path):
            print(f"❌ Error: File '{filename}' not found in music folder!")
            print("Please make sure the MP3 file is in the music_folder/ directory")
            return False
        
        self.is_playing = True
        self.current_iteration = 0
        self.total_iterations = iterations
        
        print(f"\n🎶 Now playing: {filename}")
        print(f"🔑 Token: {token}")
        
        if iterations == 0:
            print("♾️  Mode: INFINITE LOOP (until stopped)")
        else:
            print(f"🔄 Iterations: {iterations}")
            
        print("⏸️  Press Ctrl+C or choose 'Stop playback' to stop")
        print("-" * 50)
        
        try:
            if iterations == 0:
                # Infinite loop mode
                iteration_count = 0
                while self.is_playing:
                    iteration_count += 1
                    self.current_iteration = iteration_count
                    print(f"🔄 Playing iteration {iteration_count}... (Infinite mode)")
                    
                    pygame.mixer.music.load(file_path)
                    pygame.mixer.music.play()
                    
                    # Wait for the music to finish or be stopped
                    while pygame.mixer.music.get_busy() and self.is_playing:
                        time.sleep(0.1)
                        
            else:
                # Finite loop mode
                for i in range(iterations):
                    if not self.is_playing:
                        break
                        
                    self.current_iteration = i + 1
                    print(f"🔄 Playing iteration {self.current_iteration}/{iterations}...")
                    
                    pygame.mixer.music.load(file_path)
                    pygame.mixer.music.play()
                    
                    # Wait for the music to finish or be stopped
                    while pygame.mixer.music.get_busy() and self.is_playing:
                        time.sleep(0.1)
                        
            self.is_playing = False
            if iterations == 0:
                print("⏹️  Infinite playback stopped!")
            elif self.current_iteration == iterations:
                print("✅ Playback completed successfully!")
            else:
                print("⏹️  Playback stopped!")
                
        except KeyboardInterrupt:
            self.stop_playback()
            print("\n⏹️  Playback interrupted by user!")
        except pygame.error as e:
            print(f"❌ Error playing music: {e}")
            self.is_playing = False
        
        return True
    
    def stop_playback(self):
        """Stop current playback"""
        if self.is_playing:
            self.is_playing = False
            pygame.mixer.music.stop()
            print("⏹️  Playback stopped!")
    
    def get_playback_status(self):
        """Get current playback status"""
        if self.is_playing:
            if self.total_iterations == 0:
                return f"Playing iteration {self.current_iteration} (Infinite mode)"
            else:
                return f"Playing iteration {self.current_iteration}/{self.total_iterations}"
        else:
            return "No music playing"

def main():
    player = LofiMusicPlayer()
    
    # First, verify all song files are present
    player.verify_song_files()
    
    while True:
        print("\n" + "="*50)
        print("🎵 LOFI MUSIC PLAYER 🎵")
        print("="*50)
        print("1. 🎧 Play music with token")
        print("2. 📋 List available tokens")
        print("3. 🔍 Verify song files")
        print("4. ⏹️  Stop playback")
        print("5. 📊 Current status")
        print("6. 🚪 Exit")
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            print("\nAvailable tokens:")
            player.display_available_tokens()
            
            token = input("\nEnter token (e.g., NIGHT001): ").strip()
            try:
                iterations_input = input("Enter number of iterations (0 for infinite loop): ").strip()
                if iterations_input == "":
                    iterations = 1  # Default to 1 if empty
                else:
                    iterations = int(iterations_input)
                
                if iterations < 0:
                    print("❌ Iterations cannot be negative!")
                    continue
                    
                player.play_with_token(token, iterations)
            except ValueError:
                print("❌ Please enter a valid number!")
        
        elif choice == '2':
            player.display_available_tokens()
        
        elif choice == '3':
            player.verify_song_files()
        
        elif choice == '4':
            player.stop_playback()
        
        elif choice == '5':
            status = player.get_playback_status()
            print(f"\n📊 Current Status: {status}")
        
        elif choice == '6':
            player.stop_playback()
            print("👋 Goodbye! Keep relaxing with lofi!")
            break
        
        else:
            print("❌ Invalid choice! Please try again.")

# Simple function for direct usage
def play_lofi(token, iterations=1):
    """Simple function to play lofi music by token
    Args:
        token: Token for the song (e.g., 'NIGHT001')
        iterations: Number of times to loop (0 = infinite)
    """
    player = LofiMusicPlayer()
    return player.play_with_token(token, iterations)

# Advanced usage examples
def demo():
    """Demonstrate different looping options"""
    player = LofiMusicPlayer()
    
    print("🎵 DEMONSTRATING DIFFERENT LOOPING OPTIONS 🎵")
    print("=" * 50)
    
    # Example 1: Play once
    print("\n1. Playing NIGHT001 once:")
    player.play_with_token("NIGHT001", 1)
    
    # Example 2: Play 3 times
    print("\n2. Playing CALM002 three times:")
    player.play_with_token("CALM002", 3)
    
    # Example 3: Infinite loop (will run until stopped)
    print("\n3. Starting RAINY003 in infinite loop...")
    print("   (This will run forever until you stop it)")
    # player.play_with_token("RAINY003", 0)  # Uncomment to test infinite loop

if __name__ == "__main__":
    main()