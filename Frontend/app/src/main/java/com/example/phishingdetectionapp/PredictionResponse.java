package com.example.phishingdetectionapp;


public class PredictionResponse {
    private String prediction;
    private float confidence;
    private String explanation;

    public String getPrediction(){ return prediction; }
    public float getConfidence(){ return confidence; }
    public String getExplanation(){ return explanation; }
}
