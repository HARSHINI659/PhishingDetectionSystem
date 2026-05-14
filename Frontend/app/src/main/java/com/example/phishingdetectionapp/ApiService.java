package com.example.phishingdetectionapp;

import retrofit2.Call;
import retrofit2.http.Body;
import retrofit2.http.POST;

// Retrofit interface for ML API
public interface ApiService {

    @POST("predict")
    Call<PredictionResponse> getPrediction(@Body UrlRequest request);

}
