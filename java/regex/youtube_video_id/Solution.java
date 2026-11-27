package regex.youtube_video_id;

//Problem: https://edabit.com/challenge/kCAnEEzWdbYr3ps2c

import java.util.regex.*;

public class Solution {
    private static final String regex = "(?:.*watch?.*v=|.*\\.be\\/|.*/)([^&=]*|[^/]*$)";
	
	public static String solution(String link) {
		final Pattern pattern = Pattern.compile(regex);
		final Matcher matcher = pattern.matcher(link);
        if (matcher.find()) {
            return matcher.group(1);
        }
        return "";
	}

    // Runs the judge against problems/regex/youtube_video_id. Nothing to edit here.
    public static void main(String[] args) {
        judge.Judge.run(Solution.class);
    }
}
