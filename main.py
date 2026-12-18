
from newdetect import get_current_prediction

def main():
    # Get the current prediction (label and confidence)
    label, confidence = get_current_prediction()
    
    # Return these values
    return label, confidence

if __name__ == "__main__":
    label, confidence = main()
    print(f"Label: {label}, Confidence: {confidence}")