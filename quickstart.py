#!/usr/bin/env python3
"""
Quick Start Script for Fake News Detection System
Automates setup, training, and testing
"""

import os
import sys
import subprocess
import time
from pathlib import Path


def print_header(text):
    """Print formatted header"""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")


def print_step(step, text):
    """Print step information"""
    print(f"[{step}] {text}")


def check_python_version():
    """Check if Python version is compatible"""
    print_step("✓", "Checking Python version...")
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        sys.exit(1)
    print(f"   Python {version.major}.{version.minor}.{version.micro} detected")


def install_dependencies():
    """Install required packages"""
    print_step("📦", "Installing dependencies...")
    try:
        subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            check=True,
            capture_output=True
        )
        print("   ✅ Dependencies installed successfully")
    except subprocess.CalledProcessError as e:
        print(f"   ❌ Error installing dependencies: {e}")
        sys.exit(1)


def download_nltk_data():
    """Download required NLTK data"""
    print_step("📚", "Downloading NLTK data...")
    try:
        import nltk
        nltk.download('stopwords', quiet=True)
        nltk.download('punkt', quiet=True)
        print("   ✅ NLTK data downloaded")
    except Exception as e:
        print(f"   ⚠️  Warning: {e}")


def train_models():
    """Train ML models"""
    print_step("🤖", "Training models (this may take a minute)...")
    try:
        # Change to src directory
        os.chdir('src')
        result = subprocess.run(
            [sys.executable, "train.py"],
            capture_output=True,
            text=True
        )
        os.chdir('..')
        
        if result.returncode == 0:
            print("   ✅ Models trained successfully")
            # Show last few lines of output
            lines = result.stdout.strip().split('\n')
            for line in lines[-5:]:
                if line.strip():
                    print(f"      {line}")
        else:
            print(f"   ❌ Training failed: {result.stderr}")
            sys.exit(1)
    except Exception as e:
        print(f"   ❌ Error training models: {e}")
        sys.exit(1)


def test_prediction():
    """Test prediction functionality"""
    print_step("🧪", "Testing prediction...")
    try:
        sys.path.append('src')
        from predict import NewsPredictor
        
        predictor = NewsPredictor(
            model_path='models/logistic_model.pkl',
            vectorizer_path='models/vectorizer.pkl'
        )
        
        test_text = "Scientists announce breakthrough in renewable energy technology"
        result = predictor.predict(test_text)
        
        print(f"   ✅ Prediction test passed")
        print(f"      Text: {test_text[:50]}...")
        print(f"      Prediction: {result['prediction']}")
        print(f"      Confidence: {result['confidence']:.2%}")
        
    except Exception as e:
        print(f"   ❌ Prediction test failed: {e}")
        sys.exit(1)


def show_next_steps():
    """Display next steps"""
    print_header("🎉 Setup Complete!")
    
    print("Your Fake News Detection System is ready to use!\n")
    
    print("📍 Next Steps:\n")
    
    print("1. Start the API:")
    print("   uvicorn api.main:app --reload")
    print("   API will be available at: http://localhost:8000\n")
    
    print("2. View API Documentation:")
    print("   Open: http://localhost:8000/docs\n")
    
    print("3. Open the Frontend:")
    if sys.platform == 'win32':
        print("   start frontend/index.html")
    elif sys.platform == 'darwin':
        print("   open frontend/index.html")
    else:
        print("   xdg-open frontend/index.html")
    print()
    
    print("4. Test the API:")
    print("   python test_api.py\n")
    
    print("5. Use Advanced Features:")
    print("   uvicorn api.advanced_main:app --reload")
    print("   (Includes Explainable AI and URL checking)\n")
    
    print("📚 Documentation:")
    print("   - README.md - Project overview")
    print("   - USAGE_GUIDE.md - Detailed usage instructions")
    print("   - PROJECT_SUMMARY.md - Complete project summary\n")
    
    print("🚀 Quick Test:")
    print('   curl -X POST "http://localhost:8000/predict" \\')
    print('     -H "Content-Type: application/json" \\')
    print('     -d \'{"text": "Your news text here"}\'')
    print()


def main():
    """Main setup function"""
    print_header("🔍 Fake News Detection System - Quick Start")
    
    # Check if we're in the right directory
    if not Path('requirements.txt').exists():
        print("❌ Error: Please run this script from the fake-news-detector directory")
        sys.exit(1)
    
    try:
        # Step 1: Check Python version
        check_python_version()
        
        # Step 2: Install dependencies
        install_dependencies()
        
        # Step 3: Download NLTK data
        download_nltk_data()
        
        # Step 4: Train models
        train_models()
        
        # Step 5: Test prediction
        test_prediction()
        
        # Show next steps
        show_next_steps()
        
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
