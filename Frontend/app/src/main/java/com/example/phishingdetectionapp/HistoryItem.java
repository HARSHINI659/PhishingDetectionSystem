package com.example.phishingdetectionapp;

public class HistoryItem {
    private String url;
    private String result;

    public HistoryItem(String url, String result) {
        this.url = url;
        this.result = result;
    }

    public String getUrl() { return url; }
    public String getResult() { return result; }
}
