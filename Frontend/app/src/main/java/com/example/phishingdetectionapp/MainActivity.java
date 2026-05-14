package com.example.phishingdetectionapp;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.ProgressBar;

import android.widget.TextView;

import androidx.appcompat.app.AppCompatActivity;
import androidx.cardview.widget.CardView;

import java.util.HashSet;
import java.util.Set;

import retrofit2.Call;
import retrofit2.Callback;
import retrofit2.Response;
import retrofit2.Retrofit;
import retrofit2.converter.gson.GsonConverterFactory;

public class MainActivity extends AppCompatActivity {

    EditText etUrl;
    Button btnPredict, btnClear, btnHome, btnHistory;
    ProgressBar progressBar;
    CardView cardResult;
    TextView tvPrediction;
    ApiService apiService;
    SharedPreferences prefs;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        // Initialize views
        etUrl = findViewById(R.id.etUrl);
        btnPredict = findViewById(R.id.btnPredict);
        btnClear = findViewById(R.id.btnClear);
        btnHome = findViewById(R.id.btnHome);
        btnHistory = findViewById(R.id.btnHistory);
        progressBar = findViewById(R.id.progressBar);
        cardResult = findViewById(R.id.cardResult);
        tvPrediction = findViewById(R.id.tvPrediction);

        prefs = getSharedPreferences("HistoryData", MODE_PRIVATE);

        // Retrofit instance
        Retrofit retrofit = new Retrofit.Builder()
                .baseUrl("http://10.98.212.1:8000/") // your IPv4
                .addConverterFactory(GsonConverterFactory.create())
                .build();


        apiService = retrofit.create(ApiService.class);

        // Predict button
        btnPredict.setOnClickListener(v -> {
            String url = etUrl.getText().toString().trim();
            if (url.isEmpty()) {
                etUrl.setError("Enter a URL");
                return;
            }

            progressBar.setVisibility(ProgressBar.VISIBLE);
            cardResult.setVisibility(CardView.GONE);

            UrlRequest request = new UrlRequest(url);

            apiService.getPrediction(request).enqueue(new Callback<PredictionResponse>() {
                @Override
                public void onResponse(Call<PredictionResponse> call, Response<PredictionResponse> response) {
                    progressBar.setVisibility(ProgressBar.GONE);
                    if (response.isSuccessful() && response.body() != null) {
                        String result = response.body().getPrediction();
                        tvPrediction.setText("Result: " + result);
                        cardResult.setVisibility(CardView.VISIBLE);
                        saveToHistory(url + " → " + result);
                    } else {
                        tvPrediction.setText("Error: No response from server");
                        cardResult.setVisibility(CardView.VISIBLE);
                    }
                }

                @Override
                public void onFailure(Call<PredictionResponse> call, Throwable t) {
                    progressBar.setVisibility(ProgressBar.GONE);
                    tvPrediction.setText("API Error: " + t.getMessage());
                    cardResult.setVisibility(CardView.VISIBLE);
                }
            });
        });

        // Clear button
        btnClear.setOnClickListener(v -> etUrl.setText(""));

        // Bottom bar buttons
        btnHome.setOnClickListener(v -> {
            btnHome.setAlpha(0.6f); // active highlight
            btnHistory.setAlpha(1.0f); // reset other button
        });

        btnHistory.setOnClickListener(v -> {
            btnHistory.setAlpha(0.6f); // active highlight
            btnHome.setAlpha(1.0f); // reset other button
            startActivity(new Intent(MainActivity.this, HistoryActivity.class));
        });
    }

    // Save URL + result to SharedPreferences
    private void saveToHistory(String item) {
        Set<String> history = prefs.getStringSet("history", new HashSet<>());
        history.add(item);
        prefs.edit().putStringSet("history", history).apply();
    }
}
