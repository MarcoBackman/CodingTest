//Problem: https://edabit.com/challenge/kCAnEEzWdbYr3ps2c

import java.util.regex.*;

public class Day5_1 {
    private static final String regex = "(?:.*watch?.*v=|.*\\.be\\/|.*/)([^&=]*|[^/]*$)";
	
	public static String youtubeId(String link) {
		final Pattern pattern = Pattern.compile(regex);
		final Matcher matcher = pattern.matcher(link);
        if (matcher.find()) {
            return matcher.group(1);
        }
        return "";
	}
    public static void main(String[] args) {
        System.out.println(youtubeId("https://www.youtube.com/watch?v=XPEr1cArWRg"));
        System.out.println(youtubeId("https://youtu.be/BCDEDi5gDPo"));
        System.out.println(youtubeId("https://youtube.com/watch?t=4m40s&v=vxP3bY-XxY4"));
        System.out.println(youtubeId("http://www.youtube.com/watch?v=-SNQGyVW_YI&t=8871"));
    }
}
