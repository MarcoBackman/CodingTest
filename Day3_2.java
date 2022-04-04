//Problem: https://edabit.com/challenge/WtxvjezcFYGQo2v48

public class Day3_2 {

	public static String nearestChapter(Chapter[] chapter, int page) {
		double high = Double.POSITIVE_INFINITY;
		double low = Double.NEGATIVE_INFINITY;
		Chapter highChapter = null;
		Chapter lowChapter = null;
		
		for (int i = 0; i < chapter.length; i++) {
			if (page <= chapter[i].getPage()) { //If chapter number is higher than or equal to page
				if (high == Double.POSITIVE_INFINITY) { //Initial swap
					high = chapter[i].getPage();
					highChapter = chapter[i];
				} else if (high > chapter[i].getPage()) {
					high = chapter[i].getPage();
					highChapter = chapter[i];
				}	
			} else { //If chapter number is lower than page
				if (low == Double.NEGATIVE_INFINITY) { //Initial swap
					low = chapter[i].getPage();
					lowChapter = chapter[i];
				} else if (low < chapter[i].getPage()) {
					low = chapter[i].getPage();
					lowChapter = chapter[i];
				}	
			}
		}
		
		//Edge case#0 when no chapter is given
		if (chapter.length == 0) {
			return "Invalid";
		}
		
		//Edge case#1 when one chapter is given
		if (chapter.length == 1) {
			return chapter[0].getName();
		}
		//Edge case#2 when page number is not given between the chapter numbers
		if (highChapter == null) {
			return lowChapter.getName();
		} 
		
		if (lowChapter == null) {
			return highChapter.getName();
		} 
		
		//Final determination
		if ((high - page) <= (page - low)) {
			return highChapter.getName();
		} else {
			return lowChapter.getName();
		}
	}

    
    class Chapter {
        private String name;
        private int page;
        
        public Chapter(String name, int page) {
            this.name = name;
            this.page = page;
        }
        public String getName() { return name; }
        public void setName(String name) { this.name = name; }
        public int getPage() { return page; }
        public void setPage(int page) { this.page = page; }
    }

    public static void main(String[] args) {
        Day3_2 inst = new Day3_2();
        System.out.println(nearestChapter(new Chapter[] {inst.new Chapter("Chapter Four", 46),
                                                         inst.new Chapter("Chapter Five", 54)},
                                                         50));
    }
}
