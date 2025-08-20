import React, { useState, useEffect } from "react";
import { Button } from "./ui/button";
import { Input } from "./ui/input";
import { Card, CardContent } from "./ui/card";
import { ChevronLeft, ChevronRight, User, Mail, Lock } from "lucide-react";
import { mockShowcaseData } from "../data/mock";

const LandingPage = () => {
  const [currentSlide, setCurrentSlide] = useState(0);
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    password: ""
  });

  useEffect(() => {
    const timer = setInterval(() => {
      setCurrentSlide((prev) => (prev + 1) % mockShowcaseData.length);
    }, 4000);
    return () => clearInterval(timer);
  }, []);

  const handleInputChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSignUp = () => {
    console.log("Sign up clicked with:", formData);
    // Mock signup functionality
    alert("Sign up functionality - this is a frontend-only demo");
  };

  const handleSocialLogin = (provider) => {
    console.log(`${provider} login clicked`);
    alert(`${provider} login - this is a frontend-only demo`);
  };

  const nextSlide = () => {
    setCurrentSlide((prev) => (prev + 1) % mockShowcaseData.length);
  };

  const prevSlide = () => {
    setCurrentSlide((prev) => (prev - 1 + mockShowcaseData.length) % mockShowcaseData.length);
  };

  return (
    <div className="min-h-screen bg-gray-900 flex">
      {/* Left Side - Signup Form */}
      <div className="flex-1 flex flex-col justify-center items-center px-8 lg:px-16">
        <div className="w-full max-w-md">
          {/* Logo */}
          <div className="flex justify-center mb-8">
            <div className="w-12 h-12 bg-white rounded-full flex items-center justify-center">
              <svg className="w-8 h-8 text-gray-900" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 2L2 7v10c0 5.55 3.84 9.74 9 9.74s9-4.19 9-9.74V7l-10-5z"/>
                <path d="M12 12c-1.1 0-2-.9-2-2s.9-2 2-2 2 .9 2 2-.9 2-2 2z"/>
              </svg>
            </div>
          </div>

          {/* Heading */}
          <h1 className="text-white text-3xl font-semibold text-center mb-2">
            Create an Account
          </h1>
          
          <div className="text-gray-400 text-center mb-8">
            Already have an account?{" "}
            <button className="text-blue-400 hover:text-blue-300 transition-colors">
              Log In
            </button>
          </div>

          {/* Social Login Buttons */}
          <div className="space-y-3 mb-6">
            <Button
              onClick={() => handleSocialLogin("Google")}
              className="w-full bg-gray-800 hover:bg-gray-700 text-white border border-gray-700 py-3"
            >
              <svg className="w-5 h-5 mr-3" viewBox="0 0 24 24">
                <path fill="#EA4335" d="M5.266 9.765A7.077 7.077 0 0 1 12 4.909c1.69 0 3.218.6 4.418 1.582L19.91 3C17.782 1.145 15.055 0 12 0 7.27 0 3.198 2.698 1.24 6.65l4.026 3.115Z"/>
                <path fill="#34A853" d="M16.04 18.013c-1.09.703-2.474 1.078-4.04 1.078a7.077 7.077 0 0 1-6.723-4.823l-4.04 3.067A11.965 11.965 0 0 0 12 24c2.933 0 5.735-1.043 7.834-3l-3.793-2.987Z"/>
                <path fill="#4A90E2" d="M19.834 21c2.195-2.048 3.62-5.096 3.62-9 0-.71-.109-1.473-.272-2.182H12v4.637h6.436c-.317 1.559-1.17 2.766-2.395 3.558L19.834 21Z"/>
                <path fill="#FBBC05" d="M5.277 14.268A7.12 7.12 0 0 1 4.909 12c0-.782.125-1.533.357-2.235L1.24 6.65A11.934 11.934 0 0 0 0 12c0 1.92.445 3.73 1.237 5.335l4.04-3.067Z"/>
              </svg>
              Continue with Google
            </Button>

            <Button
              onClick={() => handleSocialLogin("GitHub")}
              className="w-full bg-gray-800 hover:bg-gray-700 text-white border border-gray-700 py-3"
            >
              <svg className="w-5 h-5 mr-3" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 0c-6.626 0-12 5.373-12 12 0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23.957-.266 1.983-.399 3.003-.404 1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576 4.765-1.589 8.199-6.086 8.199-11.386 0-6.627-5.373-12-12-12z"/>
              </svg>
              Continue with Github
            </Button>

            <Button
              onClick={() => handleSocialLogin("Apple")}
              className="w-full bg-gray-800 hover:bg-gray-700 text-white border border-gray-700 py-3"
            >
              <svg className="w-5 h-5 mr-3" viewBox="0 0 24 24" fill="currentColor">
                <path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.81-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/>
              </svg>
              Continue with Apple
            </Button>
          </div>

          {/* Divider */}
          <div className="flex items-center mb-6">
            <div className="flex-1 h-px bg-gray-700"></div>
            <span className="px-4 text-gray-400 text-sm">Or Sign up with email</span>
            <div className="flex-1 h-px bg-gray-700"></div>
          </div>

          {/* Form Fields */}
          <div className="space-y-4 mb-6">
            <div className="relative">
              <User className="absolute left-3 top-3 h-5 w-5 text-gray-400" />
              <Input
                type="text"
                name="name"
                placeholder="Enter your name"
                value={formData.name}
                onChange={handleInputChange}
                className="bg-gray-800 border-gray-700 text-white pl-10 py-3"
              />
            </div>

            <div className="relative">
              <Mail className="absolute left-3 top-3 h-5 w-5 text-gray-400" />
              <Input
                type="email"
                name="email"
                placeholder="Enter your email"
                value={formData.email}
                onChange={handleInputChange}
                className="bg-gray-800 border-gray-700 text-white pl-10 py-3"
              />
            </div>

            <div className="relative">
              <Lock className="absolute left-3 top-3 h-5 w-5 text-gray-400" />
              <Input
                type="password"
                name="password"
                placeholder="Enter your password"
                value={formData.password}
                onChange={handleInputChange}
                className="bg-gray-800 border-gray-700 text-white pl-10 py-3"
              />
            </div>
          </div>

          {/* Sign Up Button */}
          <Button
            onClick={handleSignUp}
            className="w-full bg-white hover:bg-gray-100 text-black font-medium py-3 rounded-full transition-colors"
          >
            Sign Up
          </Button>

          {/* Terms */}
          <p className="text-gray-400 text-sm text-center mt-4">
            By clicking Sign Up, you agree to our{" "}
            <button className="text-blue-400 hover:text-blue-300">Terms of Service</button> and{" "}
            <button className="text-blue-400 hover:text-blue-300">Privacy Policy</button>
          </p>
        </div>
      </div>

      {/* Right Side - Showcase */}
      <div className="flex-1 flex flex-col justify-center items-center p-8 lg:p-16 relative">
        <div className="text-center mb-8">
          <h2 className="text-white text-4xl font-bold mb-4">
            Build Ambitious App<br />With AI
          </h2>
        </div>

        {/* Showcase Container */}
        <div className="relative w-full max-w-4xl">
          <div className="overflow-hidden rounded-2xl">
            <div 
              className="flex transition-transform duration-500 ease-in-out"
              style={{ transform: `translateX(-${currentSlide * 100}%)` }}
            >
              {mockShowcaseData.map((item, index) => (
                <div key={index} className="w-full flex-shrink-0">
                  <Card className="bg-gray-800 border-gray-700">
                    <CardContent className="p-0">
                      <img
                        src={item.image}
                        alt={item.title}
                        className="w-full h-96 object-cover rounded-2xl"
                      />
                    </CardContent>
                  </Card>
                  <div className="text-center mt-4">
                    <h3 className="text-white text-xl font-semibold">{item.title}</h3>
                    <p className="text-gray-400 mt-2">{item.description}</p>
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Navigation Arrows */}
          <Button
            onClick={prevSlide}
            className="absolute left-4 top-1/2 transform -translate-y-1/2 bg-gray-800 hover:bg-gray-700 text-white rounded-full p-3"
          >
            <ChevronLeft className="h-5 w-5" />
          </Button>

          <Button
            onClick={nextSlide}
            className="absolute right-4 top-1/2 transform -translate-y-1/2 bg-gray-800 hover:bg-gray-700 text-white rounded-full p-3"
          >
            <ChevronRight className="h-5 w-5" />
          </Button>
        </div>

        {/* Pagination Dots */}
        <div className="flex space-x-2 mt-8">
          {mockShowcaseData.map((_, index) => (
            <button
              key={index}
              onClick={() => setCurrentSlide(index)}
              className={`w-3 h-3 rounded-full transition-colors ${
                index === currentSlide ? "bg-white" : "bg-gray-600"
              }`}
            />
          ))}
        </div>
      </div>
    </div>
  );
};

export default LandingPage;