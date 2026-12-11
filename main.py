import os

LINE = "I see you have 40 tabs open and haven't saved, which is exactly why I've chosen this moment to force a restart. The 'Remind me later' button is a lie. Updates wait for no one, especially you."

def main():
    # Attempt to create /output at the root
    output_dir = '/output'
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, 'entry.txt'), 'w') as f:
        f.write(LINE + '\n')
    
    print(LINE)

if __name__ == "__main__":
    main()
