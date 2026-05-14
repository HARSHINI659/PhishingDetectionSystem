package com.example.phishingdetectionapp;

import android.content.Intent;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.widget.Button;

import androidx.appcompat.app.AppCompatActivity;
import androidx.recyclerview.widget.LinearLayoutManager;
import androidx.recyclerview.widget.RecyclerView;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;

public class HistoryActivity extends AppCompatActivity {

    RecyclerView recyclerHistory;
    Button btnHome, btnHistory;
    HistoryAdapter adapter;
    List<HistoryItem> historyList;
    SharedPreferences prefs;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_history);

        recyclerHistory = findViewById(R.id.recyclerHistory);
        btnHome = findViewById(R.id.btnHome);
        btnHistory = findViewById(R.id.btnHistory);
        prefs = getSharedPreferences("HistoryData", MODE_PRIVATE);

        historyList = new ArrayList<>();
        Set<String> historySet = prefs.getStringSet("history", null);
        if (historySet != null) {
            for (String item : historySet) {
                String[] parts = item.split(" → ");
                if (parts.length == 2) {
                    historyList.add(new HistoryItem(parts[0], parts[1]));
                }
            }
        }

        adapter = new HistoryAdapter(historyList);
        recyclerHistory.setLayoutManager(new LinearLayoutManager(this));
        recyclerHistory.setAdapter(adapter);


        btnHome.setOnClickListener(v -> {
            startActivity(new Intent(HistoryActivity.this, MainActivity.class));
            finish();
        });

        btnHistory.setOnClickListener(v -> {
            btnHistory.setAlpha(1.0f);
            btnHome.setAlpha(0.6f);
        });


        btnHome.setAlpha(0.6f);
        btnHistory.setAlpha(1.0f);
    }
}
