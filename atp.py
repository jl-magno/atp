import os
import time
import requests
from getpass import getpass

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_header():
    clear_screen()
    print('\n\x1b[1;92m' + '='*50 + '\x1b[0m')
    print('\x1b[1;92m   FACEBOOK CUSTOM MESSAGE CYCLER TOOL   \x1b[0m')
    print('\x1b[1;92m' + '='*50 + '\x1b[0m')
    print('\x1b[1;97mOwner     : Bryson\x1b[0m')
    print('\x1b[1;97mFB UID    : 61578130127315\x1b[0m')
    print('\x1b[1;97mGitHub    : bryyot\x1b[0m')
    print('\x1b[1;92m' + '='*50 + '\x1b[0m\n')

def get_user_id(access_token):
    try:
        url = f'https://graph.facebook.com/v18.0/me?access_token={access_token}'
        response = requests.get(url)
        return response.json().get('id') if response.status_code == 200 else None
    except:
        return None

def get_custom_messages():
    print("\n\x1b[1;97mEnter your messages (type 'done' when finished):\x1b[0m")
    messages = []
    while True:
        msg = input(f"\x1b[1;96mMessage {len(messages)+1}: \x1b[0m")
        if msg.lower() == 'done':
            if len(messages) < 1:
                print("\x1b[1;91mPlease enter at least 1 message\x1b[0m")
                continue
            break
        messages.append(msg)
    return messages

def auto_post_custom():
    display_header()
    token = getpass('\x1b[1;91mEnter your Facebook access token (hidden): \x1b[0m')
    
    if not (user_id := get_user_id(token)):
        print("\x1b[1;91mInvalid token or couldn't verify account\x1b[0m")
        input("\n\x1b[1;97mPress Enter to continue...\x1b[0m")
        return
    
    messages = get_custom_messages()
    
    try:
        interval = max(30, int(input('\x1b[1;91mMinimum delay between posts (seconds, min=30): \x1b[0m') or 30))
    except:
        interval = 30
    
    try:
        total_posts = int(input('\x1b[1;91mTotal posts to send (0=unlimited): \x1b[0m') or 0)
    except:
        total_posts = 0

    print(f"\n\x1b[1;95m{'='*50}")
    print(f"READY TO POST {len(messages)} MESSAGES")
    print(f"• Delay: {interval}s | {'Unlimited' if total_posts == 0 else f'Total: {total_posts}'}")
    print(f"{'='*50}\x1b[0m")
    
    if input('\x1b[1;93mStart posting? (yes/no): \x1b[0m').lower() != 'yes':
        return
    
    post_count = 0
    try:
        while True:
            for i, message in enumerate(messages):
                try:
                    params = {
                        'message': message,
                        'access_token': token,
                        'published': 'true',
                        'privacy': 'EVERYONE'
                    }
                    response = requests.post(
                        url=f"https://graph.facebook.com/v18.0/{user_id}/feed",
                        params=params,
                        timeout=10
                    )
                    
                    if response.status_code == 200:
                        print(f"\x1b[1;92m[{time.strftime('%H:%M:%S')}] POSTED: {message[:50]}...\x1b[0m")
                    else:
                        print(f"\x1b[1;91m[{time.strftime('%H:%M:%S')}] FAILED: {response.json().get('error',{}).get('message','Unknown error')}\x1b[0m")
                    
                    post_count += 1
                    if total_posts > 0 and post_count >= total_posts:
                        raise KeyboardInterrupt
                        
                    if i < len(messages)-1 or total_posts == 0:
                        time.sleep(interval)
                        
                except Exception as e:
                    print(f"\x1b[1;91m[{time.strftime('%H:%M:%S')}] ERROR: {str(e)}\x1b[0m")
                    time.sleep(60)  # Longer wait on errors
    
    except KeyboardInterrupt:
        print("\n\x1b[1;93mStopped by user\x1b[0m")
    
    print(f"\n\x1b[1;95mCOMPLETED: {post_count} posts sent\x1b[0m")
    input("\n\x1b[1;97mPress Enter to exit...\x1b[0m")

if __name__ == "__main__":
    try:
        auto_post_custom()
    except Exception as e:
        print(f"\x1b[1;91mFatal Error: {str(e)}\x1b[0m")
        input("\n\x1b[1;97mPress Enter to exit...\x1b[0m")
